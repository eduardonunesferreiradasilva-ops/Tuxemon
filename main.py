import os
import sys

# Cria e aponta a pasta de mods/dados para Download/Tuxemon no celular
custom_dir = "/storage/emulated/0/Download/Tuxemon"
try:
    os.makedirs(os.path.join(custom_dir, "mods"), exist_ok=True)
    os.environ["TUXEMON_USER_DIR"] = custom_dir
except Exception:
    pass

# Força ativação do controle nativo na tela
os.environ["SDL_ANDROID_TRAP_BACK_BUTTON"] = "1"

import run_tuxemon

if __name__ == "__main__":
    run_tuxemon.main()
