from contacts_manager import validate_phone, validate_email

def test_phone_validation():
    assert validate_phone("+919876543210")
    assert not validate_phone("1234")

def test_email_validation():
    assert validate_email("test@example.com")
    assert not validate_email("test@com")

print("✅ All tests passed")
