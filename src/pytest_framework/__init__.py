"""
Pytest Framework for File Isolation & Resource Management

A comprehensive pytest framework implementation with advanced file-level isolation,
QoS traffic control, and quota management capabilities.
"""

__version__ = "1.0.0"
__author__ = "DaZhouYu"
__email__ = "dazhouyu@example.com"


from .core.config import Config
from .core.manager import FrameworkManager
from .isolation.manager import IsolationManager
from .qos.manager import QoSManager
from .quota.manager import QuotaManager

__all__ = [
    "Config",
    "FrameworkManager", 
    "IsolationManager",
    "QoSManager",
    "QuotaManager",
]