import control
import numpy as np

def test_environment_works():
    sys = control.ss([[-1.0]], [[1.0]], [[1.0]], [[0.0]])
    assert np.allclose(sys.poles(), [-1.0])