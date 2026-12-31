// Inferred combinational digital controller from supplied synthetic truth table.
// Assumption: reset is active-high and forces output low.
// Output is asserted only when reset=0, enable=1, input_a=1, input_b=1.
module digital_controller(
    input  wire reset,
    input  wire enable,
    input  wire input_a,
    input  wire input_b,
    output wire output_y
);
    assign output_y = (~reset) & enable & input_a & input_b;
endmodule
