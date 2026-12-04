import re
def redact(text):
    return re.sub(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", "[EMAIL]", text)
if __name__=="__main__":
    assert redact("Contact demo@example.com")=="Contact [EMAIL]"
