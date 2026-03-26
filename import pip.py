import password_utils as pu


password = pu.generate_password(14)
print("Пароль:", password)
print("Стойкость:", pu.check_password_strength(password))

passwords = pu.generate_multiple_passwords(5, 12)
print("\nСписок паролей:")
for p in passwords:
    print(p)

pu.save_passwords_to_file(passwords)
print("\nПароли сохранены в файл.")