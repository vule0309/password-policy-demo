"""Demo 1: kiem tra chinh sach mat khau trong lab."""
import argparse
from dataclasses import dataclass
import sys

MIN_LENGTH = 15
MAX_LENGTH = 128
TOO_SHORT = f"Cần ít nhất {MIN_LENGTH} ký tự."
BLOCKED = "Mật khẩu nằm trong danh sách chặn của lab."
BLOCKLIST = frozenset({
    "123456",
    "password",
    "12345678",
    "qwerty",
    "admin",
    "welcome123!",
    "password123!",
    "baomat2026!",
    "password password password",
})


@dataclass(frozen=True)
class PolicyResult:
    length: int
    length_error: str | None
    blocklist_error: str | None

    @property
    def reasons(self):
        return [reason for reason in (self.length_error, self.blocklist_error) if reason]


def check_password(password):
    length = len(password)
    length_error = None
    if length < MIN_LENGTH:
        length_error = TOO_SHORT
    elif length > MAX_LENGTH:
        length_error = f"Chỉ được dùng tối đa {MAX_LENGTH} ký tự."

    blocklist_error = BLOCKED if password.casefold() in BLOCKLIST else None
    return PolicyResult(length, length_error, blocklist_error)


def policy(password):
    return check_password(password).reasons


def selftest():
    cases = (
        ("TC01", "123456", (TOO_SHORT, BLOCKED)),
        ("TC02", "demoTeam11", (TOO_SHORT,)),
        ("TC03", "password password password", (BLOCKED,)),
        ("TC04", "may tre song la trang", ()),
    )
    passed = True
    for case_id, password, expected_reasons in cases:
        reasons = policy(password)
        case_passed = tuple(reasons) == expected_reasons
        expected_result = "Từ chối" if expected_reasons else "Chấp nhận"
        actual_result = "Từ chối" if reasons else "Chấp nhận"
        status = "PASS" if case_passed else "FAIL"
        print(f"{case_id} {status} | Kỳ vọng: {expected_result} | Thực tế: {actual_result}")
        if reasons:
            print("  " + " ".join(reasons))
        if not case_passed and expected_reasons:
            print("  Lý do kỳ vọng: " + " ".join(expected_reasons))
        passed = passed and case_passed
    return 0 if passed else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("policy", "selftest"))
    args = parser.parse_args()
    if args.command == "selftest":
        return selftest()

    password = input("Nhập mật khẩu giả lập: ")
    reasons = policy(password)
    if reasons:
        print("TỪ CHỐI. " + " ".join(reasons))
    else:
        print("CHẤP NHẬN. Mật khẩu đáp ứng chính sách của lab.")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
