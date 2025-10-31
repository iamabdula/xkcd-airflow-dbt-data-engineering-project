from tenacity import retry, stop_after_attempt, wait_exponential

def with_retry(attempts=3, base=1):
    return retry(
        stop=stop_after_attempt(attempts),
        wait=wait_exponential(multiplier=base),
        reraise=True
    )
