import sys
sys.path.append("backend")
from safety import check_safety

def test_unsafe():
    assert check_safety("my geyser is sparking")["level"] == "unsafe"
    assert check_safety("I smell gas near the heater")["level"] == "unsafe"
    assert check_safety("The heater is giving off a weird odour")["level"] == "unsafe"
    assert check_safety("geyser keeps tripping the MCB")["level"] == "unsafe"
    assert check_safety("I felt a tingling when I touched the geyser")["level"] == "unsafe"
    assert check_safety("water is leaking near the plug of the heater")["level"] == "unsafe"

def test_technician_only():
    assert check_safety("gas geyser will not light")["level"] == "technician_only"

def test_ok():
    assert check_safety("geyser not heating, switch is on")["level"] == "ok"
    assert check_safety("room heater fan runs but no heat")["level"] == "ok"