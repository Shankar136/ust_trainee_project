"""UST Trainee Project -- Sprint 1 development CLI"""
def greet(name):
    print(f"Welcome, {name}!")

def get_batch_info():
    return {
        "batch_name": "November 2026",
        "trainee_count": 5,
        "start_date": "2026-11-16"
    }    


def main():
    greet("Shiva")
    print(get_batch_info())

if __name__ == "__main__":
    main()