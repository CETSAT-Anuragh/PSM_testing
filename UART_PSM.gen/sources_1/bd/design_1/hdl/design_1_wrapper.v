//Copyright 1986-2022 Xilinx, Inc. All Rights Reserved.
//Copyright 2022-2024 Advanced Micro Devices, Inc. All Rights Reserved.
//--------------------------------------------------------------------------------
//Tool Version: Vivado v.2024.2 (lin64) Build 5239630 Fri Nov 08 22:34:34 MST 2024
//Date        : Sat Sep 20 22:31:24 2025
//Host        : anuragh-haridas-LOQ-15IRX9 running 64-bit Ubuntu 24.04.1 LTS
//Command     : generate_target design_1_wrapper.bd
//Design      : design_1_wrapper
//Purpose     : IP block netlist
//--------------------------------------------------------------------------------
`timescale 1 ps / 1 ps

module design_1_wrapper
   (reset,
    rx,
    sys_clock,
    tx,
    usb_uart_rxd,
    usb_uart_txd);
  input reset;
  input rx;
  input sys_clock;
  output tx;
  input usb_uart_rxd;
  output usb_uart_txd;

  wire reset;
  wire rx;
  wire sys_clock;
  wire tx;
  wire usb_uart_rxd;
  wire usb_uart_txd;

  design_1 design_1_i
       (.reset(reset),
        .rx(rx),
        .sys_clock(sys_clock),
        .tx(tx),
        .usb_uart_rxd(usb_uart_rxd),
        .usb_uart_txd(usb_uart_txd));
endmodule
