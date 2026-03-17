/******************************************************************************
* Copyright (C) 2023 Advanced Micro Devices, Inc. All Rights Reserved.
* SPDX-License-Identifier: MIT
******************************************************************************/
/*
 * helloworld.c: simple test application
 *
 * This application configures UART 16550 to baud rate 9600.
 * PS7 UART (Zynq) is not initialized by this application, since
 * bootrom/bsp configures it to baud rate 115200
 *
 * ------------------------------------------------
 * | UART TYPE   BAUD RATE                        |
 * ------------------------------------------------
 *   uartns550   9600
 *   uartlite    Configurable only in HW design
 *   ps7_uart    115200 (configured by bootrom/bsp)
 */


#include "psm.h"
#include "platform.h"
#include "xil_printf.h"
#include <xil_types.h>
#include <xuartlite.h>
#include "xparameters.h"
#include <stdio.h>

char command[50];// = { '\x02', 'H', 'B', 'V', '7', '8', 'b', '9', '\x03', 'E', 'F', '\r' };
char response[50] = "HI";




/*int main() {
	init_platform();
	
	hv_enable(command);
	print("INITIALISING....\n\r");
    printf( "%s\n\r", command);
    
	
	set_voltage(command, 56);
	printf( "%s\n\r", command);
    print("ABORT....\n\r");
    
    return 0;

}*/


#define uart_id XPAR_AXI_UARTLITE_1_BASEADDR  
#define uart_usb  XPAR_AXI_UARTLITE_0_BASEADDR 
XUartLite uart;  //instance
//XUartLite usb_uart; 

int main(){

    XUartLite_Initialize(&uart, uart_id);
    //XUartLite_Initialize(&usb_uart, uart_usb);
    
    print("INITIALISING>>");
    
    hv_enable(command);
    print(command);
    printf("%s\n\r", response);
    
    

    //Send command
    XUartLite_Send(&uart, (u8*)command, sizeof(command));  

    
    //set_voltage(command, 30);    
    //print(command);
    //XUartLite_Send(&uart, (u8*)command, sizeof(command));  

    //Recieve responsse
    unsigned int received = 0;
        while (received < sizeof(response)) {
            unsigned int bytes = XUartLite_Recv(&uart, (u8*)&response[received], sizeof(response) - received);
            received += bytes;

            // Stop if last byte is 0x0D
            if (received > 0 && response[received-1] == 0x0D) {
                break;
            }

            // Optional: wait a little if FIFO empty
            if (bytes == 0) {
                // simple delay or continue
            }
        }

        // Null-terminate immediately after 0x0D
        
        //response[received] = '\0';
        print("\n");
        printf("%s\n\r", response);

        //XUartLite_Send(&usb_uart, (u8*)response, received);
        return 0;
    
}

