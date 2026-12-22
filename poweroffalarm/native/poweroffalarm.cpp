/*
 * Copyright (C) 2026 The LineageOS Project
 * SPDX-License-Identifier: Apache-2.0
 */

// Power off alarm for Samsung devices.
//
// The Samsung kernel can program the PMIC RTC to power the phone on at a set
// time ("sapa"). The time is passed to /dev/power_on_alarm as the string
// "1YYYYMMDDHHMM" (UTC), or "0..." to clear it, and the kernel writes it to
// the RTC when the phone shuts down.
//
// When the phone is off and on a charger it runs in charger mode instead. In
// that mode the kernel reports an expired alarm through
// /sys/class/rtc/rtc0/alarm_boot, and something has to reboot into Android.
//
//   set: hand sys.sapa.alarm to the kernel
//   lpm: in charger mode, reboot when the alarm expires

#define LOG_TAG "PowerOffAlarm"

#include <android-base/file.h>
#include <android-base/logging.h>
#include <android-base/properties.h>
#include <android-base/strings.h>
#include <android-base/unique_fd.h>
#include <fcntl.h>
#include <linux/reboot.h>
#include <sys/ioctl.h>
#include <sys/syscall.h>
#include <unistd.h>

#include <cstring>
#include <string>

namespace {

struct alarm_timespec {
    char alarm[14];
};

#define ANDROID_ALARM_SET_ALARM_BOOT_NEW _IOW('a', 7, struct alarm_timespec)

constexpr char kDevice[] = "/dev/power_on_alarm";
constexpr char kAlarmBoot[] = "/sys/class/rtc/rtc0/alarm_boot";
constexpr char kProperty[] = "sys.sapa.alarm";
constexpr char kDisabled[] = "0000000000000";

bool IsValid(const std::string& value) {
    if (value.size() != 13 || (value[0] != '0' && value[0] != '1')) return false;
    for (char c : value) {
        if (c < '0' || c > '9') return false;
    }
    return true;
}

int Set() {
    std::string value = android::base::GetProperty(kProperty, kDisabled);
    if (!IsValid(value)) {
        LOG(ERROR) << "Ignoring invalid alarm \"" << value << "\"";
        value = kDisabled;
    }

    android::base::unique_fd fd(open(kDevice, O_RDWR | O_CLOEXEC));
    if (fd < 0) {
        PLOG(ERROR) << "Failed to open " << kDevice;
        return 1;
    }

    alarm_timespec alarm = {};
    memcpy(alarm.alarm, value.c_str(), value.size());
    if (ioctl(fd.get(), ANDROID_ALARM_SET_ALARM_BOOT_NEW, &alarm) < 0) {
        PLOG(ERROR) << "Failed to set alarm " << value;
        return 1;
    }

    LOG(INFO) << (value[0] == '1' ? "Power on alarm set to " + value.substr(1) + " UTC"
                                  : std::string("Power on alarm cleared"));
    return 0;
}

int Lpm() {
    LOG(INFO) << "Waiting for the power on alarm in charger mode";
    while (true) {
        std::string state;
        if (android::base::ReadFileToString(kAlarmBoot, &state) &&
            android::base::Trim(state) == "1") {
            LOG(INFO) << "Power on alarm expired, rebooting into Android";
            sync();
            syscall(__NR_reboot, LINUX_REBOOT_MAGIC1, LINUX_REBOOT_MAGIC2,
                    LINUX_REBOOT_CMD_RESTART2, "");
            PLOG(ERROR) << "Reboot failed";
        }
        sleep(5);
    }
}

}  // namespace

int main(int argc, char** argv) {
    android::base::InitLogging(argv, android::base::LogdLogger(android::base::SYSTEM));

    if (argc == 2 && strcmp(argv[1], "set") == 0) return Set();
    if (argc == 2 && strcmp(argv[1], "lpm") == 0) return Lpm();

    LOG(ERROR) << "Usage: " << argv[0] << " set|lpm";
    return 2;
}
