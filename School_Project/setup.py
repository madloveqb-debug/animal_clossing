from setuptools import setup, find_packages

setup(
    name="school",
    version="1.0.0",
    description="수업 및 수강생 관리 패키지 (School Management Package)",
    author="강은정",
    author_email="student@jeonju.ac.kr",
    packages=find_packages(), # 'school' 패키지를 자동 탐색
    python_requires=">=3.6",
)