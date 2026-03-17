# 2026-03-15T00:08:22.222265
import vitis

client = vitis.create_client()
client.set_workspace(path="UART_PSM")

platform = client.get_component(name="UART_PSM")
status = platform.build()

comp = client.get_component(name="PSM_test")
comp.build()

domain = platform.get_domain(name="standalone_microblaze_0")

status = domain.regenerate()

vitis.dispose()

