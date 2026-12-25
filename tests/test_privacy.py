from src.privacy import redact


def test_contact_details_are_hidden():
    text = "Email: asha@example.com\nMobile: +91 9000000000\nhttps://github.com/asha"
    assert redact(text) == "Email: [email]\nMobile: [phone]\n[link]"


def test_years_and_skills_are_kept():
    text = "B.Tech 2022 - 2026, GPA 8.02\nSkills: Python, Git, GitHub"
    assert redact(text) == text