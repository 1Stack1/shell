import os
import shutil


def main():
    """主函数：把子目录的所有文件移动到根目录，并删除空目录"""

    # ⭐⭐⭐ 在这里设置你的目录路径 ⭐⭐⭐
    download_path = "D:\\Downloads\\0_mn"  # 改成你的实际路径，比如 "C:/Users/你的名字/Downloads"

    print("=" * 50)
    print("文件整理工具 - 将子目录文件移动到根目录")
    print("=" * 50)

    # 检查目录是否存在
    if not os.path.exists(download_path):
        print(f"❌ 错误：目录不存在 - {download_path}")
        print("请检查第8行的路径是否正确")
        return

    print(f"📁 目标目录：{download_path}")
    print(f"🔍 正在扫描子目录...")

    # 统计
    moved_count = 0
    conflict_count = 0
    deleted_dirs = 0

    # 获取根目录下的所有项目
    items = os.listdir(download_path)
    print(f"找到 {len(items)} 个项目")

    # 记录处理过的目录，用于后续删除
    processed_dirs = []

    # 遍历所有项目
    for index, item in enumerate(items, 1):
        item_full_path = os.path.join(download_path, item)

        # 只处理子目录
        if os.path.isdir(item_full_path):
            print(f"\n[{index}/{len(items)}] 处理子目录：{item}")
            processed_dirs.append(item_full_path)

            # 遍历子目录下的所有文件
            file_count = 0
            for root, dirs, files in os.walk(item_full_path):
                for filename in files:
                    source_file = os.path.join(root, filename)

                    # 目标文件路径
                    target_file = os.path.join(download_path, filename)

                    # 处理文件名冲突
                    counter = 1
                    original_target = target_file
                    while os.path.exists(target_file):
                        name, ext = os.path.splitext(filename)
                        new_name = f"{name}_{counter}{ext}"
                        target_file = os.path.join(download_path, new_name)
                        counter += 1
                        conflict_count += 1

                    # 移动文件
                    try:
                        shutil.move(source_file, target_file)
                        moved_name = os.path.basename(target_file)

                        # 只显示冲突的文件名
                        if target_file != original_target:
                            print(f"  🔄 {filename} -> {moved_name} (重名)")
                        else:
                            print(f"  ✅ {filename}")

                        moved_count += 1
                        file_count += 1
                    except Exception as e:
                        print(f"  ❌ 移动失败：{filename} - {e}")

            print(f"  本目录移动了 {file_count} 个文件")

    print("\n" + "-" * 50)
    print("🗑️  正在清理空目录...")

    # 删除空目录（从深到浅）
    for dir_path in sorted(processed_dirs, key=len, reverse=True):
        try:
            # 检查目录是否为空
            if not os.listdir(dir_path):
                os.rmdir(dir_path)
                print(f"🗑️  删除空目录：{os.path.basename(dir_path)}")
                deleted_dirs += 1
            else:
                print(f"⚠️  目录非空，跳过：{os.path.basename(dir_path)}")
        except Exception as e:
            print(f"❌ 删除目录失败 {os.path.basename(dir_path)}：{e}")

    # 打印结果
    print("\n" + "=" * 50)
    print("🎉 操作完成！")
    print("=" * 50)
    print(f"📊 移动文件总数：{moved_count}")
    print(f"⚡ 文件名冲突数：{conflict_count}")
    print(f"🗑️  删除空目录数：{deleted_dirs}")

    if conflict_count > 0:
        print("\n💡 说明：重名文件已自动添加数字后缀，如 file.mp4 -> file_1.mp4")


# 运行主函数
if __name__ == "__main__":
    main()