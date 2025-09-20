from backend.db import db
from backend.services.synthetic import generate_synthetic_company


def main():
    print("Initializing DB tables...")
    db.init_db()
    print("Inserting synthetic companies...")
    for i in range(3):
        c = generate_synthetic_company(i)
        try:
            db.insert_company(c)
            print(f"Inserted {c['id']}")
        except Exception as e:
            print(f"Failed to insert {c['id']}: {e}")


if __name__ == '__main__':
    main()
