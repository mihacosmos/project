from aiogram import Dispatcher
from colorama import Fore, Style, init

# Инициализация colorama (для Windows тоже работает)
init(autoreset=True)

from . import start
from . import search
from . import history
from . import dep
from . import schema
from . import export
from . import api      # API токены
from . import logs     # системный логгер
from . import activity # активити

__all__ = ["setup_routers"]

def setup_routers(dp: Dispatcher) -> None:
    dp.include_router(start.router)
    dp.include_router(search.router)
    dp.include_router(history.router)
    dp.include_router(dep.router)
    dp.include_router(schema.router)
    dp.include_router(export.router)
    dp.include_router(api.api_router)   # API токены
    dp.include_router(activity.router)  # активити
    dp.include_router(logs.router)      # логгер всегда последним

    # 🔎 Отладочный вывод
    print(Fore.CYAN + "[INFO] Зарегистрированные роутеры:" + Style.RESET_ALL)
    for r in dp.sub_routers:
        # Название роутера
        name = getattr(r, "name", str(r))
        color = Fore.GREEN if "export" in name else Fore.YELLOW
        print(f" {color}- Router {name}{Style.RESET_ALL}")

        # Выводим список хэндлеров внутри каждого роутера
        for observer_name, observer in r.observers.items():
            handlers = observer.handlers
            if handlers:
                print(f"    {Fore.MAGENTA}• {observer_name}: {len(handlers)} хэндлер(ов){Style.RESET_ALL}")
                for h in handlers:
                    try:
                        func_name = h.callback.__name__
                    except Exception:
                        func_name = str(h.callback)
                    print(f"       {Fore.WHITE}- {func_name}{Style.RESET_ALL}")
