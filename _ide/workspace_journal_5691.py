# 2025-09-20T22:42:00.488231
import vitis

client = vitis.create_client()
client.set_workspace(path="UART_PSM")

platform = client.create_platform_component(name = "UART_PSM",hw_design = "$COMPONENT_LOCATION/../design_1_wrapper.xsa",os = "standalone",cpu = "microblaze_0",domain_name = "standalone_microblaze_0")

platform = client.get_component(name="UART_PSM")
status = platform.build()

comp = client.create_app_component(name="PSM_test",platform = "$COMPONENT_LOCATION/../UART_PSM/export/UART_PSM/UART_PSM.xpfm",domain = "standalone_microblaze_0",template = "hello_world")

status = platform.build()

comp = client.get_component(name="PSM_test")
comp.build()

status = platform.build()

comp.build()

status = comp.clean()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = comp.clean()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = comp.clean()

status = platform.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

vitis.dispose()

