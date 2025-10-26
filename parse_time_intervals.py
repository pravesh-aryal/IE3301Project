import pandas as pd

data = """Sun Oct 26 11:57:18 2025
Sun Oct 26 11:54:36 2025
Sun Oct 26 11:44:36 2025
Sun Oct 26 11:42:19 2025
Sun Oct 26 11:40:16 2025
Sat Oct 25 13:03:46 2025
Sat Oct 25 12:58:32 2025
Sat Oct 25 11:35:26 2025
Sat Oct 25 11:31:13 2025
Fri Oct 24 20:50:15 2025
Fri Oct 24 18:55:46 2025
Fri Oct 24 18:49:16 2025
Fri Oct 24 18:43:08 2025
Fri Oct 24 18:29:56 2025
Fri Oct 24 17:51:24 2025
Fri Oct 24 17:48:08 2025
Fri Oct 24 14:48:19 2025
Fri Oct 24 14:44:31 2025
Fri Oct 24 14:40:51 2025
Fri Oct 24 13:17:38 2025
Fri Oct 24 13:15:17 2025
Fri Oct 24 13:11:35 2025
Fri Oct 24 13:01:40 2025
Fri Oct 24 12:45:29 2025
Fri Oct 24 11:58:39 2025
Fri Oct 24 11:42:00 2025
Fri Oct 24 07:44:09 2025
Fri Oct 24 06:39:21 2025
Fri Oct 24 06:36:48 2025
Fri Oct 24 06:35:26 2025
Fri Oct 24 06:28:45 2025
Fri Oct 24 05:40:13 2025
Fri Oct 24 04:38:39 2025
Fri Oct 24 04:38:39 2025
Fri Oct 24 04:38:39 2025
Thu Oct 23 22:09:30 2025
Thu Oct 23 20:58:51 2025
Thu Oct 23 20:41:31 2025
Thu Oct 23 20:08:14 2025
Thu Oct 23 19:59:34 2025
Thu Oct 23 19:11:12 2025
Thu Oct 23 18:50:25 2025
Thu Oct 23 15:30:41 2025
Thu Oct 23 15:30:29 2025
Thu Oct 23 15:30:01 2025
Thu Oct 23 15:29:50 2025
Thu Oct 23 14:26:47 2025
Thu Oct 23 12:03:18 2025
Thu Oct 23 11:53:12 2025
Thu Oct 23 11:48:32 2025
Thu Oct 23 11:44:43 2025
Thu Oct 23 11:34:58 2025
Thu Oct 23 09:53:21 2025
Thu Oct 23 09:14:39 2025
Thu Oct 23 09:14:33 2025
Thu Oct 23 09:14:33 2025
Thu Oct 23 09:14:33 2025
Thu Oct 23 09:14:32 2025
Thu Oct 23 09:13:21 2025
Thu Oct 23 09:11:48 2025
Thu Oct 23 09:07:58 2025
Thu Oct 23 08:46:10 2025
Thu Oct 23 08:46:04 2025
Thu Oct 23 08:46:04 2025
Thu Oct 23 08:46:04 2025
Thu Oct 23 08:25:07 2025
Thu Oct 23 07:30:11 2025
Thu Oct 23 06:25:02 2025
Thu Oct 23 06:12:24 2025
Thu Oct 23 06:08:53 2025
Thu Oct 23 03:06:59 2025
Thu Oct 23 02:47:20 2025
Thu Oct 23 02:47:20 2025
Thu Oct 23 02:46:50 2025
Thu Oct 23 01:40:46 2025
Thu Oct 23 01:36:53 2025
Wed Oct 22 21:22:22 2025
Wed Oct 22 21:19:31 2025
Wed Oct 22 21:18:39 2025
Wed Oct 22 20:22:18 2025
Wed Oct 22 20:16:17 2025
Wed Oct 22 20:15:14 2025
Wed Oct 22 20:15:13 2025
Wed Oct 22 20:11:05 2025
Wed Oct 22 20:11:01 2025
Wed Oct 22 20:10:53 2025
Wed Oct 22 20:10:44 2025
Wed Oct 22 20:10:19 2025
Wed Oct 22 20:10:12 2025
Wed Oct 22 20:00:34 2025
Wed Oct 22 19:57:35 2025
Wed Oct 22 12:52:10 2025
Wed Oct 22 12:05:19 2025
Wed Oct 22 11:56:11 2025
Wed Oct 22 11:55:33 2025
Wed Oct 22 11:51:20 2025
Wed Oct 22 11:06:31 2025
Wed Oct 22 11:06:24 2025
Wed Oct 22 11:06:07 2025
Wed Oct 22 11:02:54 2025
Wed Oct 22 10:17:32 2025
"""

timestamps_str = data.strip().split("\n")
time_format = "%a %b %d %H:%M:%S %Y"

timestamps_dt = [
    pd.to_datetime(ts.replace("22025", "2025"), format=time_format)
    for ts in timestamps_str
]

timestamps_dt.reverse()

inter_arrival_times = [
    int((timestamps_dt[i] - timestamps_dt[i - 1]).total_seconds())
    for i in range(1, len(timestamps_dt))
]



print(inter_arrival_times)
