import logging

def safe_run(func, *args, **kwargs):
    try:
        return func(*args, **kwargs)
    except Exception as e:
        logging.error(f"Function {func.__name__} failed: {e}")
        return None
