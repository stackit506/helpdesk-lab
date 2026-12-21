"""Backup estimator for the campus computer lab."""
import math


def ask_positive(question):
    """Repeat the question until the user types a number above zero."""
    while True:
        try:
            value = float(input(question))
        except ValueError:
            print("Invalid input. Please type a number.")
            continue
        if math.isfinite(value) and value > 0:
            return value
        print("Invalid input. The value must be greater than 0.")


def ask_count(question):
    """Like ask_positive, but only accepts whole numbers."""
    while True:
        value = ask_positive(question)
        if value.is_integer():
            return int(value)
        print("Invalid input. Please type a whole number.")


file_count = ask_count("Number of files: ")

total_mb = 0
for number in range(1, file_count + 1):
    total_mb += ask_positive(f"Size of file {number} in MB: ")

storage_gb = ask_positive("Available storage in GB: ")
speed_mbps = ask_positive("Speed in Mbps: ")
# Own feature: keep more than one backup copy
copies = ask_count("Number of backup copies: ")

storage_mb = storage_gb * 1024
needed_mb = total_mb * copies
seconds = (needed_mb * 8) / speed_mbps

print()
print(f"Total size of one copy: {total_mb:.2f} MB")
print(f"Total size of all copies ({copies}): {needed_mb:.2f} MB")
print(f"Available storage: {storage_mb:.2f} MB")
if needed_mb <= storage_mb:
    print(f"The backup FITS. Free space left: {storage_mb - needed_mb:.2f} MB")
else:
    print(f"The backup DOES NOT FIT. Extra space needed: {needed_mb - storage_mb:.2f} MB")
print(f"Estimated time: {seconds:.1f} seconds ({seconds / 60:.2f} minutes)")
