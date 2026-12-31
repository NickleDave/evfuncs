import numpy as np
from evfuncs import smooth_data


def test_smooth_integer_audio_without_overflow():
    samples = np.array([200, -300, 32767, -32768], dtype=np.int16)
    result = smooth_data(samples, 1000, freq_cutoffs=None, smooth_win=1)
    np.testing.assert_allclose(result, samples.astype(float) ** 2)
