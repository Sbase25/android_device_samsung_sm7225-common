#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: 2025 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/samsung/sm7225-common',
    'hardware/qcom-caf/sm8250',
    'hardware/qcom-caf/wlan',
    'hardware/samsung',
    'vendor/qcom/opensource/commonsys/display',
    'vendor/qcom/opensource/commonsys-intf/display',
    'vendor/qcom/opensource/dataservices',
    'vendor/qcom/opensource/display',
]


lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
}

blob_fixups: blob_fixups_user_type = {
    ('vendor/lib/mediadrm/libwvdrmengine.so', 'vendor/lib/libwvhidl.so'): blob_fixup()
        .add_needed('libcrypto_shim.so'),
    'vendor/lib64/libarcsoft_multi_frame_video_hdr.so': blob_fixup()
        .clear_symbol_version('remote_handle_close')
        .clear_symbol_version('remote_handle_invoke')
        .clear_symbol_version('remote_handle_open'),
    'vendor/lib64/libdpps.so': blob_fixup()
        .replace_needed('libtinyxml2.so', 'libtinyxml2-v34.so'),
    ('vendor/lib64/libhypermotion_core.so', 'vendor/lib64/libsensorlistener.so', 'vendor/lib64/libvdis_core.so'): blob_fixup()
        .add_needed('libshim_sensorndkbridge.so'),
    ('vendor/lib64/hw/gatekeeper.mdfpp.so', 'vendor/lib64/libkeymaster_helper.so', 'vendor/lib64/libskeymaster4device.so'): blob_fixup()
        .replace_needed('libcrypto.so', 'libcrypto-v33.so'),
    'vendor/lib64/libsec-ril.so': blob_fixup()
        .binary_regex_replace(b'ril.dds.call.ongoing', b'vendor.calls.slot_id')
        .sig_replace('60 0E 40 F9 E1 03 15 AA 82 0C 80 52 E3 03 14 AA', '60 0E 40 F9 E1 03 15 AA 82 0C 80 52 30 08 0D D2'),
    # keymaster-sam
    'vendor/etc/init/android.hardware.keymaster@4.0-service.sam.rc': blob_fixup()
        .regex_replace('android.hardware.keymaster@4.0-service\n', 'android.hardware.keymaster@4.0-service.sam\n'),
    'vendor/bin/hw/android.hardware.keymaster@4.0-service.sam': blob_fixup().replace_needed('libkeymaster4.so', 'libkeymaster4-sam.so').replace_needed('libskeymaster4device.so', 'libskeymaster4device-sam.so').replace_needed('libkeymaster_messages.so', 'libkeymaster_messages-sam.so').replace_needed('libkeymaster_portable.so', 'libkeymaster_portable-sam.so').replace_needed('libpuresoftkeymasterdevice.so', 'libpuresoftkeymasterdevice-sam.so').replace_needed('libkeymaster4support.so', 'libkeymaster4support-sam.so').replace_needed('libkeymaster_helper.so', 'libkeymaster_helper-sam.so').replace_needed('libsoft_attestation_cert.so', 'libsoft_attestation_cert-sam.so').replace_needed('libkeymaster4_1support.so', 'libkeymaster4_1support-sam.so').replace_needed('libcrypto.so', 'libcrypto-v33.so'),
    'vendor/lib64/libkeymaster4-sam.so': blob_fixup().replace_needed('libkeymaster4.so', 'libkeymaster4-sam.so').replace_needed('libskeymaster4device.so', 'libskeymaster4device-sam.so').replace_needed('libkeymaster_messages.so', 'libkeymaster_messages-sam.so').replace_needed('libkeymaster_portable.so', 'libkeymaster_portable-sam.so').replace_needed('libpuresoftkeymasterdevice.so', 'libpuresoftkeymasterdevice-sam.so').replace_needed('libkeymaster4support.so', 'libkeymaster4support-sam.so').replace_needed('libkeymaster_helper.so', 'libkeymaster_helper-sam.so').replace_needed('libsoft_attestation_cert.so', 'libsoft_attestation_cert-sam.so').replace_needed('libkeymaster4_1support.so', 'libkeymaster4_1support-sam.so').replace_needed('libcrypto.so', 'libcrypto-v33.so'),
    'vendor/lib64/libskeymaster4device-sam.so': blob_fixup().replace_needed('libkeymaster4.so', 'libkeymaster4-sam.so').replace_needed('libskeymaster4device.so', 'libskeymaster4device-sam.so').replace_needed('libkeymaster_messages.so', 'libkeymaster_messages-sam.so').replace_needed('libkeymaster_portable.so', 'libkeymaster_portable-sam.so').replace_needed('libpuresoftkeymasterdevice.so', 'libpuresoftkeymasterdevice-sam.so').replace_needed('libkeymaster4support.so', 'libkeymaster4support-sam.so').replace_needed('libkeymaster_helper.so', 'libkeymaster_helper-sam.so').replace_needed('libsoft_attestation_cert.so', 'libsoft_attestation_cert-sam.so').replace_needed('libkeymaster4_1support.so', 'libkeymaster4_1support-sam.so').replace_needed('libcrypto.so', 'libcrypto-v33.so'),
    'vendor/lib64/libkeymaster_messages-sam.so': blob_fixup().replace_needed('libkeymaster4.so', 'libkeymaster4-sam.so').replace_needed('libskeymaster4device.so', 'libskeymaster4device-sam.so').replace_needed('libkeymaster_messages.so', 'libkeymaster_messages-sam.so').replace_needed('libkeymaster_portable.so', 'libkeymaster_portable-sam.so').replace_needed('libpuresoftkeymasterdevice.so', 'libpuresoftkeymasterdevice-sam.so').replace_needed('libkeymaster4support.so', 'libkeymaster4support-sam.so').replace_needed('libkeymaster_helper.so', 'libkeymaster_helper-sam.so').replace_needed('libsoft_attestation_cert.so', 'libsoft_attestation_cert-sam.so').replace_needed('libkeymaster4_1support.so', 'libkeymaster4_1support-sam.so').replace_needed('libcrypto.so', 'libcrypto-v33.so'),
    'vendor/lib64/libkeymaster_portable-sam.so': blob_fixup().replace_needed('libkeymaster4.so', 'libkeymaster4-sam.so').replace_needed('libskeymaster4device.so', 'libskeymaster4device-sam.so').replace_needed('libkeymaster_messages.so', 'libkeymaster_messages-sam.so').replace_needed('libkeymaster_portable.so', 'libkeymaster_portable-sam.so').replace_needed('libpuresoftkeymasterdevice.so', 'libpuresoftkeymasterdevice-sam.so').replace_needed('libkeymaster4support.so', 'libkeymaster4support-sam.so').replace_needed('libkeymaster_helper.so', 'libkeymaster_helper-sam.so').replace_needed('libsoft_attestation_cert.so', 'libsoft_attestation_cert-sam.so').replace_needed('libkeymaster4_1support.so', 'libkeymaster4_1support-sam.so').replace_needed('libcrypto.so', 'libcrypto-v33.so'),
    'vendor/lib64/libpuresoftkeymasterdevice-sam.so': blob_fixup().replace_needed('libkeymaster4.so', 'libkeymaster4-sam.so').replace_needed('libskeymaster4device.so', 'libskeymaster4device-sam.so').replace_needed('libkeymaster_messages.so', 'libkeymaster_messages-sam.so').replace_needed('libkeymaster_portable.so', 'libkeymaster_portable-sam.so').replace_needed('libpuresoftkeymasterdevice.so', 'libpuresoftkeymasterdevice-sam.so').replace_needed('libkeymaster4support.so', 'libkeymaster4support-sam.so').replace_needed('libkeymaster_helper.so', 'libkeymaster_helper-sam.so').replace_needed('libsoft_attestation_cert.so', 'libsoft_attestation_cert-sam.so').replace_needed('libkeymaster4_1support.so', 'libkeymaster4_1support-sam.so').replace_needed('libcrypto.so', 'libcrypto-v33.so'),
    'vendor/lib64/libkeymaster4support-sam.so': blob_fixup().replace_needed('libkeymaster4.so', 'libkeymaster4-sam.so').replace_needed('libskeymaster4device.so', 'libskeymaster4device-sam.so').replace_needed('libkeymaster_messages.so', 'libkeymaster_messages-sam.so').replace_needed('libkeymaster_portable.so', 'libkeymaster_portable-sam.so').replace_needed('libpuresoftkeymasterdevice.so', 'libpuresoftkeymasterdevice-sam.so').replace_needed('libkeymaster4support.so', 'libkeymaster4support-sam.so').replace_needed('libkeymaster_helper.so', 'libkeymaster_helper-sam.so').replace_needed('libsoft_attestation_cert.so', 'libsoft_attestation_cert-sam.so').replace_needed('libkeymaster4_1support.so', 'libkeymaster4_1support-sam.so').replace_needed('libcrypto.so', 'libcrypto-v33.so'),
    'vendor/lib64/libkeymaster_helper-sam.so': blob_fixup().replace_needed('libkeymaster4.so', 'libkeymaster4-sam.so').replace_needed('libskeymaster4device.so', 'libskeymaster4device-sam.so').replace_needed('libkeymaster_messages.so', 'libkeymaster_messages-sam.so').replace_needed('libkeymaster_portable.so', 'libkeymaster_portable-sam.so').replace_needed('libpuresoftkeymasterdevice.so', 'libpuresoftkeymasterdevice-sam.so').replace_needed('libkeymaster4support.so', 'libkeymaster4support-sam.so').replace_needed('libkeymaster_helper.so', 'libkeymaster_helper-sam.so').replace_needed('libsoft_attestation_cert.so', 'libsoft_attestation_cert-sam.so').replace_needed('libkeymaster4_1support.so', 'libkeymaster4_1support-sam.so').replace_needed('libcrypto.so', 'libcrypto-v33.so'),
    'vendor/lib64/libsoft_attestation_cert-sam.so': blob_fixup().replace_needed('libkeymaster4.so', 'libkeymaster4-sam.so').replace_needed('libskeymaster4device.so', 'libskeymaster4device-sam.so').replace_needed('libkeymaster_messages.so', 'libkeymaster_messages-sam.so').replace_needed('libkeymaster_portable.so', 'libkeymaster_portable-sam.so').replace_needed('libpuresoftkeymasterdevice.so', 'libpuresoftkeymasterdevice-sam.so').replace_needed('libkeymaster4support.so', 'libkeymaster4support-sam.so').replace_needed('libkeymaster_helper.so', 'libkeymaster_helper-sam.so').replace_needed('libsoft_attestation_cert.so', 'libsoft_attestation_cert-sam.so').replace_needed('libkeymaster4_1support.so', 'libkeymaster4_1support-sam.so').replace_needed('libcrypto.so', 'libcrypto-v33.so'),
    'vendor/lib64/libkeymaster4_1support-sam.so': blob_fixup().replace_needed('libkeymaster4.so', 'libkeymaster4-sam.so').replace_needed('libskeymaster4device.so', 'libskeymaster4device-sam.so').replace_needed('libkeymaster_messages.so', 'libkeymaster_messages-sam.so').replace_needed('libkeymaster_portable.so', 'libkeymaster_portable-sam.so').replace_needed('libpuresoftkeymasterdevice.so', 'libpuresoftkeymasterdevice-sam.so').replace_needed('libkeymaster4support.so', 'libkeymaster4support-sam.so').replace_needed('libkeymaster_helper.so', 'libkeymaster_helper-sam.so').replace_needed('libsoft_attestation_cert.so', 'libsoft_attestation_cert-sam.so').replace_needed('libkeymaster4_1support.so', 'libkeymaster4_1support-sam.so').replace_needed('libcrypto.so', 'libcrypto-v33.so'),
}  # fmt: skip

module = ExtractUtilsModule(
    'sm7225-common',
    'samsung',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
