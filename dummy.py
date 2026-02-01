from faker import Faker

fake = Faker()

def generate_dummy_data(count: int) -> list[dict]:
    return [
        {
            "id": id+1,
            "name": fake.name(),
            "address": fake.address()
        }
        for id in range(count)
    ]