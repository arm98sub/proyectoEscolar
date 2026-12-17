"""Legacy entry point disabled to protect existing school records.

Use the explicit, idempotent Django management command for fictitious data:
    python manage.py seed_demo --force

The management command requires demo passwords and never deletes real records.
"""

import sys


def main():
    print(
        "Este script antiguo fue deshabilitado porque eliminaba alumnos y grupos. "
        "Para crear datos ficticios, utiliza: "
        "python manage.py seed_demo --force"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
