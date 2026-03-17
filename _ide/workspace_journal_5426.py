# 2025-09-22T18:06:21.480849
import vitis

client = vitis.create_client()
client.set_workspace(path="UART_PSM")

platform = client.get_component(name="UART_PSM")
status = platform.build()

comp = client.get_component(name="PSM_test")
comp.build()

vitis.dispose()

