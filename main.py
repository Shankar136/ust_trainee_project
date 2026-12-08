"""UST Trainee Project -- Sprint 1 production CLI"""
def greet(name):
    print(f"Welcome, {name}!")

def get_batch_info():
    return {
        "batch_name": "November 2026",
        "trainee_count": 5,
        "start_date": "2026-11-16"
    }    
def get_summary():
    return "UST Trainee Project - Batch November 2026"

def main():
    greet("Shiva")
    print(get_batch_info())
    print(get_summary())

if __name__ == "__main__":
    main()