from services.backup_service import create_backup

backup_path = create_backup()

print("Резервная копия создана:")
print(backup_path)