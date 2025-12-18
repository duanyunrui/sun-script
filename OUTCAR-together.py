import os
import shutil
import hashlib

def copy_outcar_with_hierarchy(pwd):
    """
    扁平化版本：将所有OUTCAR文件复制到OUTCAR文件夹，按文件夹层级结构命名
    """
    # 创建汇总目录
    summary_folder = os.path.join(pwd, 'OUTCAR')
    if not os.path.exists(summary_folder):
        os.makedirs(summary_folder)
        print(f"Created summary directory: {summary_folder}")

    # 计数器
    copied_count = 0
    skipped_count = 0
    
    # 递归遍历所有文件夹
    for root, dirs, files in os.walk(pwd):
        # 跳过汇总目录本身，避免递归复制
        if root.startswith(summary_folder):
            continue
            
        # 检查当前文件夹中是否有OUTCAR文件
        outcar_path = os.path.join(root, 'OUTCAR')
        if os.path.exists(outcar_path):
            # 获取相对于pwd的路径
            relative_path = os.path.relpath(root, pwd)
            
            # 将路径分割为各个文件夹层级
            path_parts = relative_path.split(os.sep)
            
            # 构建新文件名
            if relative_path == '.':
                # 如果在根目录下
                new_name = "OUTCAR_root"
            else:
                # 使用所有层级的文件夹名构建文件名
                new_name = "OUTCAR_" + "_".join(path_parts)
            
            # 处理文件名过长的情况
            if len(new_name) > 200:  # 留一些余量
                # 如果文件名太长，使用哈希值缩短但仍保留部分路径信息
                hash_suffix = hashlib.md5(relative_path.encode()).hexdigest()[:8]
                # 保留前两级目录和哈希值
                if len(path_parts) >= 2:
                    shortened_parts = path_parts[:2] + [f"hash_{hash_suffix}"]
                else:
                    shortened_parts = path_parts + [f"hash_{hash_suffix}"]
                new_name = "OUTCAR_" + "_".join(shortened_parts)
                print(f"Warning: Path too long, using shortened name: {new_name}")
            
            # 构建目标文件路径
            new_outcar_path = os.path.join(summary_folder, new_name)
            
            # 检查目标文件是否已存在（处理重名情况）
            counter = 1
            original_new_outcar_path = new_outcar_path
            while os.path.exists(new_outcar_path):
                name_parts = os.path.splitext(original_new_outcar_path)
                new_outcar_path = f"{name_parts[0]}_{counter:02d}{name_parts[1] if name_parts[1] else ''}"
                counter += 1
            
            # 复制文件
            try:
                shutil.copy2(outcar_path, new_outcar_path)
                print(f"✓ Copied: {relative_path}/OUTCAR -> OUTCAR/{os.path.basename(new_outcar_path)}")
                copied_count += 1
            except Exception as e:
                print(f"✗ Error copying {outcar_path}: {e}")
                skipped_count += 1
    
    # 输出统计信息
    print("\n" + "="*50)
    print("操作完成！")
    print(f"成功复制: {copied_count} 个OUTCAR文件")
    print(f"汇总目录: {summary_folder}")
    print("="*50)

# 主程序
if __name__ == "__main__":
    # 当前路径
    current_path = os.getcwd()
    
    print("开始执行OUTCAR文件汇总操作...")
    print(f"工作目录: {current_path}")
    print("正在扫描所有文件夹中的OUTCAR文件...\n")
    
    # 执行扁平化版本
    copy_outcar_with_hierarchy(current_path)
