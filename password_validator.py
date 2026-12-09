
def validate_password(password):
    numbers = "0123456789"
    
    if " " not in password and any(n in password for n in numbers) and len(password) in range(8, 21):
        return True
    else:
        return False

print(len("a                 20"))