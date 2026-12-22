/*
 * Copyright (C) 2026 The LineageOS Project
 * SPDX-License-Identifier: Apache-2.0
 */

package org.lineageos.poweroffalarm;

import android.app.AlarmManager;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.os.SystemProperties;
import android.util.Log;

import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;
import java.util.TimeZone;

/**
 * Passes the next alarm clock to the kernel, so that the phone powers itself on
 * shortly before the alarm when it is switched off.
 */
public class AlarmReceiver extends BroadcastReceiver {

    private static final String TAG = "PowerOffAlarm";
    private static final String PROPERTY = "sys.sapa.alarm";
    private static final String DISABLED = "0000000000000";

    // Booting takes about one to two minutes, a first boot after an update longer.
    private static final long BOOT_TIME_MS = 3 * 60 * 1000;

    @Override
    public void onReceive(Context context, Intent intent) {
        AlarmManager alarmManager = context.getSystemService(AlarmManager.class);
        AlarmManager.AlarmClockInfo next = alarmManager.getNextAlarmClock();

        String value = DISABLED;
        if (next != null) {
            long powerOn = next.getTriggerTime() - BOOT_TIME_MS;
            if (powerOn > System.currentTimeMillis()) {
                SimpleDateFormat format = new SimpleDateFormat("yyyyMMddHHmm", Locale.US);
                format.setTimeZone(TimeZone.getTimeZone("UTC"));
                value = "1" + format.format(new Date(powerOn));
            }
        }

        if (!value.equals(SystemProperties.get(PROPERTY))) {
            Log.i(TAG, "Power on alarm: " + value + " (" + intent.getAction() + ")");
            SystemProperties.set(PROPERTY, value);
        }
    }
}
