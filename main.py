import os
import sys
from hcloud import Client
from hcloud.servers import ServersClient


def get_input(name: str) -> str:
    """Legge un input passato dalla GitHub Action come variabile d'ambiente INPUT_<NAME>."""
    value = os.environ.get(f"INPUT_{name.upper()}", "").strip()
    if not value:
        print(f"::error::Input '{name}' è obbligatorio ma non è stato fornito.")
        sys.exit(1)
    return value


class HzManager:
    client: Client = None

    def __init__(self, token):
        self.client = Client(
            token=token,
            application_name="HzManager",
            application_version="v1.0.0",
        )

    def shutdown(self, servers: list):
        for server_name in servers:
            server = self.client.servers.get_by_name(name=server_name)
            if server is None:
                print(f"::warning::Server '{server_name}' non trovato, saltato.")
                continue
            print(f"::notice::Trovato {server.id=} {server.name=} {server.status=}")
            if server.status == "off":
                print(f"::notice::Il server '{server.name}' è già spento, nessuna azione necessaria.")
            else:
                print(f"::notice::Spegnimento del server '{server.name}' in corso...")
                server_client = ServersClient(self.client)
                server_client.shutdown(server)
                print(f"::notice::Comando di shutdown inviato a '{server.name}'.")

    def power_on(self, servers: list):
        for server_name in servers:
            server = self.client.servers.get_by_name(name=server_name)
            if server is None:
                print(f"::warning::Server '{server_name}' non trovato.")
                continue
            print(f"::notice::Trovato {server.id=} {server.name=} {server.status=}")
            if server.status == "running":
                print(f"::notice::Il server '{server.name}' è già acceso, nessuna azione necessaria.")
            else:
                print(f"::notice::Accensione del server '{server.name}' in corso...")
                server_client = ServersClient(self.client)
                server_client.power_on(server)
                print(f"::notice::Comando di accensione inviato a '{server.name}'.")

SUPPORTED_ACTIONS = {"shutdown", "power_on"}

if __name__ == '__main__':
    token = get_input("token")
    servers_raw = get_input("servers")
    action = get_input("action")

    servers = [s.strip() for s in servers_raw.split(",") if s.strip()]
    if not servers:
        print("::error::Nessun server valido specificato nell'input 'servers'.")
        sys.exit(1)

    if action not in SUPPORTED_ACTIONS:
        print(f"::error::Azione '{action}' non supportata. Azioni disponibili: {', '.join(SUPPORTED_ACTIONS)}")
        sys.exit(1)

    manager = HzManager(token=token)

    if action == "shutdown":
        manager.shutdown(servers)
    elif action == "power_on":
        manager.power_on(servers)
