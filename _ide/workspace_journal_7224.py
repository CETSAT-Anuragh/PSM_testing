# 2025-09-29T08:21:35.750578
import vitis

client = vitis.create_client()
client.set_workspace(path="UART_PSM")

platform = client.get_component(name="UART_PSM")
status = platform.build()

comp = client.get_component(name="PSM_test")
comp.build()

status = platform.build()

status = platform.build()

comp.build()

vitis.dispose()

