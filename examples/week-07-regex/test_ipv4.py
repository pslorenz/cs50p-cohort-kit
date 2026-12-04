from ipv4 import is_ipv4, is_ipv4_stdlib, looks_like_ipv4


def test_looks_like_ipv4():
    assert looks_like_ipv4("192.168.1.10")
    assert looks_like_ipv4("10.0.0.1")
    assert not looks_like_ipv4("10.0.0")
    assert not looks_like_ipv4("10.0.0.1.5")
    assert not looks_like_ipv4("ip: 10.0.0.1")


def test_looks_like_ipv4_known_limit():
    # The shape is right, the address is not. This is the lesson.
    assert looks_like_ipv4("999.999.999.999")


def test_is_ipv4():
    assert is_ipv4("192.168.1.10")
    assert is_ipv4("0.0.0.0")
    assert is_ipv4("255.255.255.255")
    assert not is_ipv4("256.1.1.1")
    assert not is_ipv4("999.999.999.999")
    assert not is_ipv4("10.0.0")


def test_is_ipv4_stdlib():
    assert is_ipv4_stdlib("192.168.1.10")
    assert not is_ipv4_stdlib("256.1.1.1")
    assert not is_ipv4_stdlib("10.0.0")
