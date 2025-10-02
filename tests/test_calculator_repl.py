import pytest
from unittest.mock import patch, MagicMock
from decimal import Decimal
from app.calculator_repl import calculator_repl
from app.calculator import Calculator
from app.operations import OperationFactory
from app.exceptions import OperationError, ValidationError


# -----------------------------
# Test exiting the REPL
# -----------------------------
@patch("builtins.input", side_effect=["exit"])
@patch("builtins.print")
def test_calculator_repl_exit(mock_print, mock_input):
    with patch("app.calculator_repl.Calculator.save_history") as mock_save:
        calculator_repl()
        mock_save.assert_called_once()
        mock_print.assert_any_call("History saved successfully.")
        mock_print.assert_any_call("Goodbye!")


# -----------------------------
# Test help command
# -----------------------------
@patch("builtins.input", side_effect=["help", "exit"])
@patch("builtins.print")
def test_calculator_repl_help(mock_print, mock_input):
    calculator_repl()
    mock_print.assert_any_call("\nAvailable commands:")


# -----------------------------
# Test performing addition
# -----------------------------
@patch("builtins.input", side_effect=["add", "2", "3", "exit"])
@patch("builtins.print")
def test_calculator_repl_addition(mock_print, mock_input):
    calculator_repl()
    # The result should be printed as Decimal('5') normalized
    mock_print.assert_any_call("\nResult: 5")


# -----------------------------
# Test cancel operation
# -----------------------------
@patch("builtins.input", side_effect=["add", "cancel", "exit"])
@patch("builtins.print")
def test_calculator_repl_cancel_first_number(mock_print, mock_input):
    calculator_repl()
    



