from core.security import hash_password
from core.security import verify_password

def test_hash_password():
    password = "mysecretpassword"
    hashed_password = hash_password(password)
    assert hashed_password != password  
    assert len(hashed_password) > 0 
    assert isinstance(hashed_password, str) 

def test_verify_password():
    password = "mysecretpassword"
    hashed_password = hash_password(password)
    assert verify_password(password, hashed_password) 
    assert not verify_password("wrongpassword", hashed_password)  