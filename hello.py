def say_hello(name: str) -> str:
    """向某人打招呼"""
    return f"Hello, {name}!"

def main() -> None:
    """主函数"""
    print(say_hello("World"))
    print(say_hello("GitHub"))

if __name__ == "__main__":
    main()