import hashlib
def enabled(user_id, flag, percentage):
    if not 0 <= percentage <= 100:
        raise ValueError("invalid percentage")
    bucket=int(hashlib.sha256(f"{flag}:{user_id}".encode()).hexdigest()[:8],16)%100
    return bucket<percentage
if __name__=="__main__":
    assert enabled("demo","beta",100)
    assert not enabled("demo","beta",0)
