import os
import sys
import traceback

# Define o diretório interno seguro do app (evita travamento por permissão no Android 11+)
app_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(app_dir)

# Força ativação do controle virtual do SDL2 na tela
os.environ["SDL_ANDROID_TRAP_BACK_BUTTON"] = "1"

try:
    # Tenta pedir permissão de armazenamento se a biblioteca android estiver presente
    from android.permissions import request_permissions, Permission
    request_permissions([
        Permission.READ_EXTERNAL_STORAGE,
        Permission.WRITE_EXTERNAL_STORAGE
    ])
except Exception:
    pass

try:
    import run_tuxemon
    if __name__ == "__main__":
        run_tuxemon.main()
except Exception as e:
    # Se o jogo fechar, salva o motivo exato em um arquivo na pasta Download
    try:
        with open("/storage/emulated/0/Download/tuxemon_erro.txt", "w") as f:
            f.write(traceback.format_exc())
    except Exception:
        pass
    raise
