import os
import re

# 在这里设置你的目录路径
DIRECTORY_PATH = r"D:\图片助手(ImageAssistant)_批量图片下载器\www.v2ph.com"


def rename_files(directory_path):
    """
    重命名目录中的文件，将 (1)、(2)等后缀转换为字母前缀
    例如：
    10001 (1).png -> a10001.png
    10002 (2).png -> b10002.png
    """

    # 检查目录是否存在
    if not os.path.exists(directory_path):
        print(f"错误：目录 '{directory_path}' 不存在")
        return

    # 用于统计重命名数量
    renamed_count = 0

    # 递归遍历所有目录和文件
    for root, dirs, files in os.walk(directory_path):
        print(f"\n正在处理目录: {root}")

        for filename in files:
            # 获取文件的完整路径
            file_path = os.path.join(root, filename)

            # 分离文件名和扩展名
            name, ext = os.path.splitext(filename)

            # 匹配文件名中的" (数字)"模式，如" (1)"、" (2)"等
            match = re.search(r'\s+\((\d+)\)$', name)

            if match:
                # 提取括号内的数字（页数）
                bracket_number = int(match.group(1))

                # 将括号数字转换为对应的字母（1->a, 2->b, ..., 26->z）
                prefix = number_to_letters(bracket_number)

                # 移除原来的" (数字)"部分，保留基础文件名
                base_name = re.sub(r'\s+\(\d+\)$', '', name)

                # 构建新的文件名
                new_name = f"{prefix}{base_name}{ext}"
                new_path = os.path.join(root, new_name)

                # 检查新文件名是否已存在
                if os.path.exists(new_path):
                    print(f"警告：文件 '{new_name}' 已存在，跳过重命名 '{filename}'")
                    continue

                # 重命名文件
                try:
                    os.rename(file_path, new_path)
                    print(f"重命名: '{filename}' -> '{new_name}'")
                    renamed_count += 1
                except OSError as e:
                    print(f"重命名 '{filename}' 时出错: {e}")

    print(f"\n完成！共重命名了 {renamed_count} 个文件")


def number_to_letters(number):
    """
    将数字转换为字母序列
    1 -> a, 2 -> b, ..., 26 -> z, 27 -> aa, 28 -> ab, 以此类推
    """
    result = ""
    while number > 0:
        number -= 1
        result = chr(ord('a') + number % 26) + result
        number //= 26
    return result


def main():
    # 确认操作
    print(f"将要处理目录: {os.path.abspath(DIRECTORY_PATH)}")
    print("此操作将递归处理所有子目录中的文件")

    confirm = input("确定要继续重命名吗？(y/n): ").strip().lower()

    if confirm in ['y', 'yes']:
        rename_files(DIRECTORY_PATH)
    else:
        print("操作已取消")


if __name__ == "__main__":
    main()