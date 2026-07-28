from vault.crypto import generate_master_key, encrypt, decrypt

def test_generate_master_key():
    key = generate_master_key()
    assert isinstance(key, str)
    assert len(key) > 0

def test_encrypt_decrypt_roundtrip():
    key = generate_master_key()
    plaintext = "postgres://user:pass@localhost/db"
    ciphertext = encrypt(plaintext, key)
    assert ciphertext != plaintext
    assert decrypt(ciphertext, key) == plaintext

def test_different_keys_produce_different_ciphertext():
    key1 = generate_master_key()
    key2 = generate_master_key()
    ct1 = encrypt("same-value", key1)
    ct2 = encrypt("same-value", key2)
    assert ct1 != ct2

def test_wrong_key_raises():
    key = generate_master_key()
    wrong_key = generate_master_key()
    ciphertext = encrypt("secret", key)
    try:
        decrypt(ciphertext, wrong_key)
        assert False, "Should have raised"
    except Exception:
        pass
