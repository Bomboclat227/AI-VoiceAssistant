import os
from datetime import datetime

def backup():
    name = f"backup_{datetime.now().strftime('%Y_%m_%d_%H_%M')}.sql"
    os.system(f'pg_dump voiceai > ../backups/{name}')
    print("Бэкап создан:", name)

if __name__ == "__main__":
    backup()
