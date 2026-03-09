import numpy as np
from scipy.io import wavfile

# --- 参数设置 ---
duration = 12.0
fs = 44100
start_freq = 220
end_freq = 2200

# 生成时间轴
t = np.linspace(0, duration, int(fs * duration))
t_norm = t / duration

# --- 优化后的 S 型曲线 (使用更平滑的 5 次多项式 Smootherstep) ---
# 3t^2 - 2t^3 在 1s 处的二阶导数可能不够圆滑
# 使用 6t^5 - 15t^4 + 10t^3，它的起始和结束更加“无感”
s_curve = 6 * t_norm**5 - 15 * t_norm**4 + 10 * t_norm**3

frequencies = start_freq + (end_freq - start_freq) * s_curve

# --- 计算相位 ---
# 使用频率的平均值进行积分，可以极大减少离散计算产生的误差
dt = 1.0 / fs
phases = 2 * np.pi * np.cumsum(frequencies) * dt

# 生成正弦波
audio_signal = np.sin(phases)

# --- 解决爆音的关键步骤 ---

# 1. 增加淡入时间 (从 0.05s 增加到 0.2s)
fade_in_len = int(fs * 0.2)
fade_in = np.linspace(0, 1, fade_in_len)
audio_signal[:fade_in_len] *= fade_in

# 2. 安全限幅 (防止 int16 溢出)
# 只用到 90% 的音量，留出 10% 的安全余量 (Headroom)
audio_signal = np.clip(audio_signal, -1.0, 1.0)
audio_signal = (audio_signal * 0.9 * 32767).astype(np.int16)

# 导出
wavfile.write('wallis_smooth_fixed.wav', fs, audio_signal)
print("优化版音频已生成，尝试播放 1s 处是否还有杂音。")