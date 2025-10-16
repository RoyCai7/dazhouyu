
import shutil
import os

class IsolationManager:
    def __init__(self, mode: str = "file"):
        self.mode = mode

    def isolate(self, test_file: str) -> str:
        """
        文件级隔离POC：将测试文件复制到独立目录，返回隔离后的路径
        """
        if self.mode != "file":
            return test_file
        base_dir = os.path.dirname(test_file)
        isolated_dir = os.path.join(base_dir, "isolated")
        os.makedirs(isolated_dir, exist_ok=True)
        basename = os.path.basename(test_file)
        isolated_file = os.path.join(isolated_dir, basename)
        shutil.copy2(test_file, isolated_file)
        return isolated_file
