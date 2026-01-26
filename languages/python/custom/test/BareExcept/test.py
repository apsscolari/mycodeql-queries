"""
Test cases for BareExcept query.
This file contains both compliant and non-compliant examples.
"""

# NON_COMPLIANT: Bare except clause
def parse_int_bare_except(s: str) -> int:
    try:
        return int(s)
    except:  # DETECT: Bare except clause
        return 0


# COMPLIANT: Specific exception type
def parse_int_specific(s: str) -> int:
    try:
        return int(s)
    except ValueError:
        return 0


# NON_COMPLIANT: Bare except with pass
def process_data_bare_except():
    try:
        risky_operation()
    except:  # DETECT: Bare except clause
        pass


# COMPLIANT: Specific exception with pass
def process_data_specific():
    try:
        risky_operation()
    except IOError:
        pass


# NON_COMPLIANT: Bare except that logs
def read_file_bare_except(filename):
    try:
        with open(filename) as f:
            return f.read()
    except:  # DETECT: Bare except clause
        print("Error reading file")
        return None


# COMPLIANT: Multiple specific exceptions
def read_file_specific(filename):
    try:
        with open(filename) as f:
            return f.read()
    except (IOError, OSError) as e:
        print(f"Error reading file: {e}")
        return None


# COMPLIANT: Catch Exception (not bare)
def process_with_exception_base(data):
    try:
        return process(data)
    except Exception as e:
        log_error(e)
        return None


# NON_COMPLIANT: Nested bare except
def nested_bare_except():
    try:
        try:
            dangerous_operation()
        except:  # DETECT: Bare except clause
            cleanup()
    except ValueError:
        pass


# COMPLIANT: Nested with specific exceptions
def nested_specific():
    try:
        try:
            dangerous_operation()
        except KeyError:
            cleanup()
    except ValueError:
        pass


# NON_COMPLIANT: Bare except in loop
def process_items_bare_except(items):
    results = []
    for item in items:
        try:
            results.append(process(item))
        except:  # DETECT: Bare except clause
            continue
    return results


# COMPLIANT: Specific exception in loop
def process_items_specific(items):
    results = []
    for item in items:
        try:
            results.append(process(item))
        except (ValueError, TypeError):
            continue
    return results


# NON_COMPLIANT: Bare except with finally
def operation_with_finally_bare():
    try:
        perform_operation()
    except:  # DETECT: Bare except clause
        handle_error()
    finally:
        cleanup()


# COMPLIANT: Specific exception with finally
def operation_with_finally_specific():
    try:
        perform_operation()
    except RuntimeError:
        handle_error()
    finally:
        cleanup()


# Helper functions (not real implementations, just for test structure)
def risky_operation():
    pass

def process(data):
    return data

def log_error(e):
    pass

def dangerous_operation():
    pass

def cleanup():
    pass

def perform_operation():
    pass

def handle_error():
    pass
