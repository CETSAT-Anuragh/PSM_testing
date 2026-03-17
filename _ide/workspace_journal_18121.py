# 2025-10-31T10:25:53.219688
import vitis

client = vitis.create_client()
client.set_workspace(path="UART_PSM")

platform = client.get_component(name="UART_PSM")
status = platform.build()

comp = client.get_component(name="PSM_test")
comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

vitis.dispose()

