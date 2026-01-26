def parse_int(s: str) -> int:
    try:
        return int(s)
    except ValueError:  # GOOD: Catches only ValueError
        return 0

def read_config(filename):
    try:
        with open(filename) as f:
            return f.read()
    except (IOError, OSError) as e:  # GOOD: Catches specific file-related exceptions
        print(f"Error reading file: {e}")
        return None

# If you really need to catch most exceptions, use Exception explicitly
def process_with_logging(data):
    try:
        return process(data)
    except Exception as e:  # ACCEPTABLE: Explicitly catches Exception, not bare except
        log_error(e)
        return None
