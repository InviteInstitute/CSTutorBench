/* Auto-generated from VEXVRReferenceTable.json */


Blockly.Blocks['pg_drivetrain_drive'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("drive")
        .appendField(new Blockly.FieldDropdown([["forward","FORWARD"], ["reverse","REVERSE"]]), "DIRECTION");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_drivetrain_drive");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_drivetrain_drive_for'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("drive")
        .appendField(new Blockly.FieldDropdown([["forward","FORWARD"], ["reverse","REVERSE"]]), "DIRECTION")
        .appendField("for")
        .appendField(new Blockly.FieldNumber(200), "DISTANCE")
        .appendField(new Blockly.FieldDropdown([["mm","MM"], ["inches","INCHES"]]), "UNITS");
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_drivetrain_drive_for");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_drivetrain_turn'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("turn")
        .appendField(new Blockly.FieldDropdown([["right","RIGHT"], ["left","LEFT"]]), "DIRECTION");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_drivetrain_turn");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_drivetrain_turn_for'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("turn")
        .appendField(new Blockly.FieldDropdown([["right","RIGHT"], ["left","LEFT"]]), "DIRECTION")
        .appendField("for")
        .appendField(new Blockly.FieldNumber(90), "ANGLE")
        .appendField(new Blockly.FieldDropdown([["degrees","DEGREES"], ["turns","TURNS"]]), "UNITS");
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_drivetrain_turn_for");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_drivetrain_turn_to_heading'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("turn to heading")
        .appendField(new Blockly.FieldNumber(90), "ANGLE")
        .appendField(new Blockly.FieldDropdown([["degrees","DEGREES"]]), "UNITS");
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_drivetrain_turn_to_heading");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_drivetrain_turn_to_rotation'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("turn to rotation")
        .appendField(new Blockly.FieldNumber(90), "ANGLE")
        .appendField(new Blockly.FieldDropdown([["degrees","DEGREES"]]), "UNITS");
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_drivetrain_turn_to_rotation");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_drivetrain_stop_driving'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("stop driving");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_drivetrain_stop_driving");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_drivetrain_set_drive_velocity'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("set drive velocity to")
        .appendField(new Blockly.FieldNumber(50), "VELOCITY")
        .appendField(new Blockly.FieldDropdown([["%","PERCENT"]]), "UNITS");
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_drivetrain_set_drive_velocity");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_drivetrain_set_turn_velocity'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("set turn velocity to")
        .appendField(new Blockly.FieldNumber(50), "VELOCITY")
        .appendField(new Blockly.FieldDropdown([["%","PERCENT"]]), "UNITS");
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_drivetrain_set_turn_velocity");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_drivetrain_set_drive_heading'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("set drive heading to")
        .appendField(new Blockly.FieldNumber(0), "ANGLE")
        .appendField(new Blockly.FieldDropdown([["degrees","DEGREES"]]), "UNITS");
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_drivetrain_set_drive_heading");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_drivetrain_set_drive_rotation'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("set drive rotation to")
        .appendField(new Blockly.FieldNumber(0), "ANGLE")
        .appendField(new Blockly.FieldDropdown([["degrees","DEGREES"]]), "UNITS");
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_drivetrain_set_drive_rotation");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_drivetrain_set_drive_timeout'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("set drive timeout to")
        .appendField(new Blockly.FieldNumber(2), "TIME")
        .appendField(new Blockly.FieldDropdown([["seconds","SECONDS"]]), "UNITS");
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_drivetrain_set_drive_timeout");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_magnet_set_magnet_state'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("set magnet to")
        .appendField(new Blockly.FieldDropdown([["boost","BOOST"], ["drop","DROP"]]), "STATE");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_magnet_set_magnet_state");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_looks_move_pen'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("move robot pen")
        .appendField(new Blockly.FieldDropdown([["down","DOWN"], ["up","UP"]]), "STATE");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_looks_move_pen");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_looks_set_pen_width'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("set robot pen to")
        .appendField(new Blockly.FieldDropdown([["thin","THIN"], ["medium","MEDIUM"], ["wide","WIDE"], ["extra wide","EXTRA_WIDE"]]), "WIDTH");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_looks_set_pen_width");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_looks_set_pen_color'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("set robot pen color to")
        .appendField(new Blockly.FieldDropdown([["black","BLACK"], ["red","RED"], ["green","GREEN"], ["blue","BLUE"]]), "COLOR");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_looks_set_pen_color");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_looks_set_pen_color_plus'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("set pen color to");
    this.appendValueInput("COLOR")
        .setCheck(null);
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_looks_set_pen_color_plus");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_looks_fill_color_plus'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("fill area with color");
    this.appendValueInput("COLOR")
        .setCheck(null);
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_looks_fill_color_plus");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_looks_print'] = {
  init: function() {
    this.appendValueInput("TEXT")
        .setCheck(null)
        .appendField("print");
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_looks_print");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_looks_next_row'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("set cursor to next row");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_looks_next_row");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_looks_clear_all_rows'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("clear all rows");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_looks_clear_all_rows");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_looks_set_print_precision'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("set print precision to")
        .appendField(new Blockly.FieldNumber(2), "PRECISION");
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_looks_set_print_precision");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_looks_set_print_color'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("set print color to")
        .appendField(new Blockly.FieldDropdown([["black","BLACK"], ["red","RED"], ["green","GREEN"], ["blue","BLUE"]]), "COLOR");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_looks_set_print_color");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_control_wait'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("wait")
        .appendField(new Blockly.FieldNumber(1), "TIME")
        .appendField("seconds");
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_control_wait");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_control_wait_until'] = {
  init: function() {
    this.appendValueInput("CONDITION")
        .setCheck("Boolean")
        .appendField("wait until");
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_control_wait_until");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_control_repeat'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("repeat")
        .appendField(new Blockly.FieldNumber(10), "TIMES")
        .appendField("times");
    this.appendStatementInput("DO");
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_control_repeat");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_control_forever'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("forever");
    this.appendStatementInput("DO");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_control_forever");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_control_repeat_until'] = {
  init: function() {
    this.appendValueInput("CONDITION")
        .setCheck("Boolean")
        .appendField("repeat until");
    this.appendStatementInput("DO");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_control_repeat_until");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_control_while'] = {
  init: function() {
    this.appendValueInput("CONDITION")
        .setCheck("Boolean")
        .appendField("while");
    this.appendStatementInput("DO");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_control_while");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_control_if_then'] = {
  init: function() {
    this.appendValueInput("CONDITION")
        .setCheck("Boolean")
        .appendField("if");
    this.appendStatementInput("DO")
        .appendField("then");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_control_if_then");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_control_if_then_else'] = {
  init: function() {
    this.appendValueInput("CONDITION")
        .setCheck("Boolean")
        .appendField("if");
    this.appendStatementInput("DO")
        .appendField("then");
    this.appendStatementInput("ELSE")
        .appendField("else");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_control_if_then_else");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_control_if_elseif_else'] = {
  init: function() {
    this.appendValueInput("IF0")
        .setCheck("Boolean")
        .appendField("if");
    this.appendStatementInput("DO0")
        .appendField("then");
    this.appendStatementInput("ELSE")
        .appendField("else");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_control_if_elseif_else");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_control_break'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("break");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_control_break");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_control_stop_project'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("stop project");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_control_stop_project");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_sensing_drive_is_done'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("drive is done?");
    this.setOutput(true, "Boolean");
    this.setColour(230);
    this.setTooltip("pg_sensing_drive_is_done");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_sensing_drive_is_moving'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("drive is moving?");
    this.setOutput(true, "Boolean");
    this.setColour(230);
    this.setTooltip("pg_sensing_drive_is_moving");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_sensing_optical_near_object'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("front eye near object?");
    this.setOutput(true, "Boolean");
    this.setColour(230);
    this.setTooltip("pg_sensing_optical_near_object");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_sensing_optical_color'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("front eye detects")
        .appendField(new Blockly.FieldDropdown([["red","RED"], ["green","GREEN"], ["blue","BLUE"], ["none","NONE"]]), "COLOR");
    this.setOutput(true, "Boolean");
    this.setColour(230);
    this.setTooltip("pg_sensing_optical_color");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_sensing_distance_found'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("distance found object?");
    this.setOutput(true, "Boolean");
    this.setColour(230);
    this.setTooltip("pg_sensing_distance_found");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_sensing_distance_distance'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("distance in")
        .appendField(new Blockly.FieldDropdown([["mm","MM"], ["inches","INCHES"]]), "UNITS");
    this.setOutput(true, "Number");
    this.setColour(230);
    this.setTooltip("pg_sensing_distance_distance");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_sensing_optical_brightness'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("brightness in")
        .appendField(new Blockly.FieldDropdown([["%","PERCENT"]]), "UNITS");
    this.setOutput(true, "Number");
    this.setColour(230);
    this.setTooltip("pg_sensing_optical_brightness");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_sensing_position'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("position")
        .appendField(new Blockly.FieldDropdown([["X","X"], ["Y","Y"]]), "AXIS")
        .appendField("in")
        .appendField(new Blockly.FieldDropdown([["mm","MM"], ["inches","INCHES"]]), "UNITS");
    this.setOutput(true, "Number");
    this.setColour(230);
    this.setTooltip("pg_sensing_position");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_sensing_position_angle'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("position angle")
        .appendField(new Blockly.FieldDropdown([["degrees","DEGREES"]]), "UNITS");
    this.setOutput(true, "Number");
    this.setColour(230);
    this.setTooltip("pg_sensing_position_angle");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_sensing_timer_value'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("timer");
    this.setOutput(true, "Number");
    this.setColour(230);
    this.setTooltip("pg_sensing_timer_value");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_sensing_reset_timer'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("reset timer");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_sensing_reset_timer");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_sensing_bumper'] = {
  init: function() {
    this.appendDummyInput()
        .appendField(new Blockly.FieldDropdown([["Left","LEFT"], ["Right","RIGHT"]]), "LOCATION")
        .appendField("bumper pressed?");
    this.setOutput(true, "Boolean");
    this.setColour(230);
    this.setTooltip("pg_sensing_bumper");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_operator_and_or'] = {
  init: function() {
    this.appendValueInput("A")
        .setCheck("Boolean");
    this.appendValueInput("B")
        .setCheck("Boolean")
        .appendField(new Blockly.FieldDropdown([["and","AND"], ["or","OR"]]), "OP");
    this.setInputsInline(true);
    this.setOutput(true, "Boolean");
    this.setColour(230);
    this.setTooltip("pg_operator_and_or");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_operator_not'] = {
  init: function() {
    this.appendValueInput("BOOL")
        .setCheck("Boolean")
        .appendField("not");
    this.setOutput(true, "Boolean");
    this.setColour(230);
    this.setTooltip("pg_operator_not");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_operator_range'] = {
  init: function() {
    this.appendDummyInput()
        .appendField(new Blockly.FieldNumber(50), "VAL")
        .appendField(new Blockly.FieldDropdown([["<","LT"], [">","GT"], ["=","EQ"]]), "OP")
        .appendField(new Blockly.FieldNumber(50), "LIMIT");
    this.setInputsInline(true);
    this.setOutput(true, "Boolean");
    this.setColour(230);
    this.setTooltip("pg_operator_range");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_operator_contains'] = {
  init: function() {
    this.appendValueInput("STR")
        .setCheck("String");
    this.appendValueInput("SUB")
        .setCheck("String")
        .appendField("contains");
    this.setInputsInline(true);
    this.setOutput(true, "Boolean");
    this.setColour(230);
    this.setTooltip("pg_operator_contains");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_operator_join'] = {
  init: function() {
    this.appendValueInput("A")
        .setCheck(null)
        .appendField("join");
    this.appendValueInput("B")
        .setCheck(null);
    this.setInputsInline(true);
    this.setOutput(true, "String");
    this.setColour(230);
    this.setTooltip("pg_operator_join");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_operator_find'] = {
  init: function() {
    this.appendValueInput("SUB")
        .setCheck("String")
        .appendField("position of");
    this.appendValueInput("STR")
        .setCheck("String")
        .appendField("in");
    this.setInputsInline(true);
    this.setOutput(true, "Number");
    this.setColour(230);
    this.setTooltip("pg_operator_find");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_operator_random'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("pick random")
        .appendField(new Blockly.FieldNumber(1), "MIN")
        .appendField("to")
        .appendField(new Blockly.FieldNumber(10), "MAX");
    this.setInputsInline(true);
    this.setOutput(true, "Number");
    this.setColour(230);
    this.setTooltip("pg_operator_random");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_operator_round'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("round")
        .appendField(new Blockly.FieldNumber(3.5), "NUM");
    this.setOutput(true, "Number");
    this.setColour(230);
    this.setTooltip("pg_operator_round");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_operator_function'] = {
  init: function() {
    this.appendDummyInput()
        .appendField(new Blockly.FieldDropdown([["abs","ABS"], ["floor","FLOOR"], ["ceiling","CEILING"], ["sqrt","SQRT"]]), "OP")
        .appendField("of")
        .appendField(new Blockly.FieldNumber(100), "NUM");
    this.setOutput(true, "Number");
    this.setColour(230);
    this.setTooltip("pg_operator_function");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_operator_function_atan2'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("atan2 of y:")
        .appendField(new Blockly.FieldNumber(10), "Y")
        .appendField("x:")
        .appendField(new Blockly.FieldNumber(10), "X");
    this.setInputsInline(true);
    this.setOutput(true, "Number");
    this.setColour(230);
    this.setTooltip("pg_operator_function_atan2");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_operator_remainder'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("remainder of")
        .appendField(new Blockly.FieldNumber(10), "A")
        .appendField("/")
        .appendField(new Blockly.FieldNumber(3), "B");
    this.setInputsInline(true);
    this.setOutput(true, "Number");
    this.setColour(230);
    this.setTooltip("pg_operator_remainder");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_operator_convert'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("convert to number")
        .appendField(new Blockly.FieldNumber(10), "VAL");
    this.setOutput(true, "Number");
    this.setColour(230);
    this.setTooltip("pg_operator_convert");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_variables_boolean_variable'] = {
  init: function() {
    this.appendDummyInput()
        .appendField(new Blockly.FieldVariable("myVariable"), "VAR");
    this.setOutput(true, "Boolean");
    this.setColour(230);
    this.setTooltip("pg_variables_boolean_variable");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_variables_set_variable'] = {
  init: function() {
    this.appendValueInput("VALUE")
        .setCheck(null)
        .appendField("set")
        .appendField(new Blockly.FieldVariable("myVariable"), "VAR")
        .appendField("to");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_variables_set_variable");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_variables_change_variable'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("change")
        .appendField(new Blockly.FieldVariable("myVariable"), "VAR")
        .appendField("by")
        .appendField(new Blockly.FieldNumber(1), "VALUE");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_variables_change_variable");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_variables_set_boolean_variable'] = {
  init: function() {
    this.appendValueInput("VALUE")
        .setCheck("Boolean")
        .appendField("set")
        .appendField(new Blockly.FieldVariable("myVariable"), "VAR")
        .appendField("to");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_variables_set_boolean_variable");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_events_when_started'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("when started");
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_events_when_started");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_events_when_bumper'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("when bumper pressed");
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_events_when_bumper");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_events_optical_detect_object'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("when eye sensor detects")
        .appendField(new Blockly.FieldDropdown([["red","RED"], ["green","GREEN"], ["blue","BLUE"]]), "COLOR");
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_events_optical_detect_object");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_events_when_timer'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("when timer >")
        .appendField(new Blockly.FieldNumber(1), "TIME");
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_events_when_timer");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_events_when_broadcasted'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("when I receive")
        .appendField(new Blockly.FieldTextInput("message1"), "MSG");
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_events_when_broadcasted");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_events_broadcast'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("broadcast")
        .appendField(new Blockly.FieldTextInput("message1"), "MSG");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_events_broadcast");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['pg_events_broadcast_and_wait'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("broadcast")
        .appendField(new Blockly.FieldTextInput("message1"), "MSG")
        .appendField("and wait");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("pg_events_broadcast_and_wait");
    this.setHelpUrl("");
  }
};

Blockly.Blocks['aim_other_comment'] = {
  init: function() {
    this.appendDummyInput()
        .appendField("comment")
        .appendField(new Blockly.FieldTextInput("..."), "COMMENT");
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(230);
    this.setTooltip("aim_other_comment");
    this.setHelpUrl("");
  }
};
