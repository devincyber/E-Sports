import os
from Infrastructure.logger import log

TOURNAMENT_PATH = "data/Wales_E-Sports.txt"


def validate_field(entry):
    return entry if entry is not None else ""


def register_new_user(user):
    os.makedirs(os.path.dirname(TOURNAMENT_PATH), exist_ok=True)
    exists = os.path.exists(TOURNAMENT_PATH)

    with open(TOURNAMENT_PATH, "a") as file:
        if not exists:
            file.write("username|email|password|first_name|last_name|age|twitch|discord|steam|coin|role\n")
        user_record = (
            f"{validate_field(user.username)}|{validate_field(user.email)}|{validate_field(user.password)}|"
            f"{validate_field(user.first_name)}|{validate_field(user.last_name)}|{validate_field(user.age)}|"
            f"{validate_field(user.twitch)}|{validate_field(user.discord)}|{validate_field(user.steam)}|"
            f"{validate_field(user.coin)}|{validate_field(user.role)}\n"
        )
        file.write(user_record)


def get_user_by_email(email):
    try:
        with open(TOURNAMENT_PATH, "r") as file:
            for line in file:
                data_segments = line.strip().split("|")
                if len(data_segments) < 3:
                    continue
                stored_email = data_segments[1].strip().lower()
                if stored_email == email.lower().strip():
                    return {
                        "username": data_segments[0],
                        "email": data_segments[1],
                        "password": data_segments[2],
                    }
            return None
    except FileNotFoundError:
        return None


def fetch_all_users():
    users = []
    try:
        with open(TOURNAMENT_PATH, "r") as file:
            for i, line in enumerate(file):
                if i == 0:
                    continue

                parsed_line = line.strip().split("|")
                if len(parsed_line) < 11:
                    log(f"Invalid line skipped: {line.strip()}", "fetch_all_users", "WARNING")
                    continue

                user = {
                    "username": parsed_line[0],
                    "email": parsed_line[1],
                    "first_name": parsed_line[3],
                    "last_name": parsed_line[4],
                    "age": parsed_line[5],
                    "twitch": parsed_line[6],
                    "discord": parsed_line[7],
                    "steam": parsed_line[8],
                    "coin": parsed_line[9],
                    "role": parsed_line[10],
                }
                users.append(user)

        log(f"{len(users)} users loaded successfully", "fetch_all_users", "INFO")
        return users
    except FileNotFoundError as e:
        log(e, "fetch_all_users", "ERROR")
        return []
    except Exception as e:
        log(e, "fetch_all_users", "CRITICAL")
        return []