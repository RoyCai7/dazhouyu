from pydantic import BaseModel
from typing import List, Optional


class EnvironmentRequirement(BaseModel):
    python_version: str
    packages: List[str]
    os: Optional[str] = None
    cpu: Optional[str] = None
    memory: Optional[str] = None
    extra: Optional[dict] = None

    def match(self, actual: dict) -> bool:
        """环境匹配算法，支持精确和模糊匹配"""
        if self.python_version and actual.get("python_version") != self.python_version:
            return False
        if self.os and actual.get("os") != self.os:
            return False
        if self.cpu and actual.get("cpu") != self.cpu:
            return False
        if self.memory and actual.get("memory") != self.memory:
            return False
        if self.packages:
            actual_pkgs = set(actual.get("packages", []))
            if not set(self.packages).issubset(actual_pkgs):
                return False
        # 可扩展 extra 字段的自定义规则
        return True

class ConflictRule(BaseModel):
    name: str
    description: str
    condition: dict
    action: str  # e.g. "isolate", "abort", "warn"

class Config(BaseModel):
    isolation_enabled: bool = True
    qos_enabled: bool = True
    quota_enabled: bool = True
    environment: EnvironmentRequirement = EnvironmentRequirement(
        python_version="3.8",
        packages=["pytest"],
        os="linux",
        cpu="x86_64",
        memory="2G"
    )
    file_isolation_mode: str = "file"
    qos_bandwidth_limit: Optional[str] = None
    quota_disk_limit: Optional[str] = None
    conflict_rules: List[ConflictRule] = [
        ConflictRule(
            name="file_write_conflict",
            description="同一文件被多个测试写入时需隔离",
            condition={"type": "file", "access": "write", "multi": True},
            action="isolate"
        ),
        ConflictRule(
            name="quota_exceed",
            description="目录配额超限时终止测试",
            condition={"type": "quota", "exceed": True},
            action="abort"
        ),
        ConflictRule(
            name="qos_limit",
            description="QoS流量超限时警告",
            condition={"type": "qos", "exceed": True},
            action="warn"
        ),
    ]
