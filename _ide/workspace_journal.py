# 2026-03-17T10:30:08.989713
import vitis

client = vitis.create_client()
client.set_workspace(path="UART_PSM")

platform = client.get_component(name="UART_PSM")
status = platform.build()

comp = client.get_component(name="PSM_test")
comp.build()

