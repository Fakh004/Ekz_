from sqlalchemy.orm import Session
from database import SessionLocal
from models import User, Role, Permission, Absctractbase

def get_or_create_permission(db: Session, name: str):
    permission = db.query(Permission).filter(Permission.name == name).first()
    if not permission:
        permission = Permission(name=name)
        db.add(permission)
        db.commit()
        db.refresh(permission)
    return permission

def get_or_create_role(db: Session, name: str):
    role = db.query(Role).filter(Role.name == name).first()
    if not role:
        role = Role(name=name)
        db.add(role)
        db.commit()
        db.refresh(role)
    return role

CRUD_OPERATIONS = ["create", "read", "update", "delete"]

def create_all_permissions(db: Session):
    all_perms = []
    for model in Absctractbase.__subclasses__():
        model_name = model.__tablename__
        for op in CRUD_OPERATIONS:
            perm_name = f"{op}_{model_name}"
            perm = get_or_create_permission(db, perm_name)
            all_perms.append(perm)
    return all_perms

def create_superuser(db: Session, admin_role: Role):
    user = db.query(User).filter(User.username == "admin").first()
    if not user:
        user = User(username="admin", password="admin0404")
        user.roles.append(admin_role)
        db.add(user)
        db.commit()
        db.refresh(user)
    return user

if __name__ == "__main__":
    db = SessionLocal()
    try:
        all_generated_permissions = create_all_permissions(db)
        admin_role = get_or_create_role(db, "admin")
        admin_role.permissions = all_generated_permissions
        db.commit()
        create_superuser(db, admin_role)
    finally:
        db.close()