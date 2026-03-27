import mcdreforged.api.all  as MCDR
import psutil
import time

PLUGIN_METADATA = {
    'id': 'automatic_process_priority',
    'version': '1.0.0',
    'name': 'Automatic Process Priority'
}

# REALTIME, HIGH, ABOVE_NORMAL, NORMAL, BELOW_NORMAL, IDLE
priority = 'HIGH'
delay = 5

def on_server_start(server: MCDR.PluginServerInterface):
    time.sleep(delay)
    pid = server.get_server_pid_all()
    if pid.__len__() == 0:
        return

    if psutil.WINDOWS:
        if priority == 'REALTIME':
            priority_value = psutil.REALTIME_PRIORITY_CLASS
        elif priority == 'HIGH':
            priority_value = psutil.HIGH_PRIORITY_CLASS
        elif priority == 'ABOVE_NORMAL':
            priority_value = psutil.ABOVE_NORMAL_PRIORITY_CLASS
        elif priority == 'NORMAL':
            priority_value = psutil.NORMAL_PRIORITY_CLASS
        elif priority == 'BELOW_NORMAL':
            priority_value = psutil.BELOW_NORMAL_PRIORITY_CLASS
        elif priority == 'IDLE':
            priority_value = psutil.IDLE_PRIORITY_CLASS
        else:
            server.logger.error(f'Unknown priority: {priority}')
            return
    else:
        if priority == 'REALTIME':
            priority_value = -20
        elif priority == 'HIGH':
            priority_value = -10
        elif priority == 'ABOVE_NORMAL':
            priority_value = -5
        elif priority == 'NORMAL':
            priority_value = 0
        elif priority == 'BELOW_NORMAL':
            priority_value = 5
        elif priority == 'IDLE':
            priority_value = 15
        else:
            server.logger.error(f'Unknown priority: {priority}')
            return
    
    for p in pid:
        set_process_priority(server, p, priority_value)

def set_process_priority(server: MCDR.PluginServerInterface, pid: int, priority_value):
    try:
        p = psutil.Process(pid)
        p.nice(priority_value)
        server.logger.info(f"✅ 成功设置 PID {pid} 的优先级为: {p.nice()}")
    except psutil.AccessDenied:
        server.logger.error(f"❌ 权限不足！需要管理员/root 权限。")
    except psutil.NoSuchProcess:
        server.logger.error(f"❌ 未找到 PID 为 {pid} 的进程。")
    except Exception as e:
        server.logger.error(f"❌ 设置失败: {e}")
