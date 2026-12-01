#
# SPDX-FileCopyrightText: 2026 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

LOCAL_PATH := $(call my-dir)

ifneq ($(filter yupei,$(TARGET_DEVICE)),)
ifeq ($(TARGET_FORCE_PREBUILT_KERNEL),true)
YUPEI_RAW_DTBS := $(sort $(wildcard device/xiaomi/yupei-kernel/dtb/*.dtb))
YUPEI_DTB_PATCHER := $(LOCAL_PATH)/configs/camera/patch_dtb_icp_pc.py

$(PRODUCT_OUT)/dtb.img: $(YUPEI_RAW_DTBS) $(YUPEI_DTB_PATCHER)
	@mkdir -p $(dir $@)
	python3 $(YUPEI_DTB_PATCHER) $@ $(YUPEI_RAW_DTBS)
endif
endif
