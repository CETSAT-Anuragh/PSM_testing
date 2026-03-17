# 2025-09-22T16:49:13.229836
import vitis

client = vitis.create_client()
client.set_workspace(path="UART_PSM")

vitis.dispose()

