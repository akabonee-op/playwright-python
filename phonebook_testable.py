import os

FILENAME = "contacts.txt"

# 1.파일에서 기존 데이터 불러오기
def load_contacts():
    contacts_dict = {}  # 내부 딕셔너리 이름 변경
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            for line in file:
                name, number = line.strip().split(",")
                contacts_dict[name] = number
    return contacts_dict

# 2. 연락처 추가하기
def add_contacts(phonebook, new_data=None):  # 함수 이름 명확히, 변수는 phonebook
    if new_data is None:
        new_data = {
            "보나": "010-1234-5678",
            "민수": "010-3333-4444",
            "지영": "010-7777-8888"
        }

    for name, number in new_data.items():
        phonebook[name] = number
    return phonebook

# 3. 파일에 저장하기
def save_contacts(phonebook):
    with open(FILENAME, "w") as file:
        for name, number in phonebook.items():
            file.write(f"{name},{number}\n")

# 4. 전화번호부 출력
def show_contacts(phonebook):
    for name, number in phonebook.items():
        print(f"{name:<10}: {number}")

# 5.자동 검증용 함수
def assert_contact_exists(phonebook, name, number):
    assert phonebook.get(name) == number, f"{name}의 번호가 {number}가 아니에요!"

# 6.전체 흐름 (직접 실행용)
def main():
    phonebook = load_contacts()
    phonebook = add_contacts(phonebook)
    save_contacts(phonebook)
    print("\n----- 전화번호부 출력 -----")
    show_contacts(phonebook)

# 7.파일 직접 실행 시만 main() 동작
if __name__ == "__main__":
    main()
