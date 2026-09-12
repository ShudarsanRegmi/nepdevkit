import React from "react";
import {
  getDistrictsByProvince,
  getProvinces,
  type District,
  type NepalAddress,
} from "@nepdevkit/core";

export interface AddressPickerProps {
  value?: Partial<NepalAddress>;
  districts?: readonly District[];
  onChange?: (address: Partial<NepalAddress>) => void;
  locale?: "en" | "np";
  disabled?: boolean;
  className?: string;
}

export function AddressPicker({
  value = {},
  districts = [],
  onChange,
  locale = "en",
  disabled = false,
  className,
}: AddressPickerProps): React.ReactElement {
  const provinces = getProvinces();
  const filteredDistricts =
    value.provinceId !== undefined
      ? getDistrictsByProvince(districts, value.provinceId)
      : [];

  return (
    <div className={className} style={{ display: "flex", gap: "8px", flexWrap: "wrap" }}>
      <select
        aria-label="Province"
        disabled={disabled}
        value={value.provinceId ?? ""}
        onChange={(e) => {
          const provinceId = e.target.value ? Number(e.target.value) : undefined;
          onChange?.({ provinceId, districtId: undefined });
        }}
      >
        <option value="">{locale === "np" ? "प्रदेश छान्नुहोस्" : "Select Province"}</option>
        {provinces.map((p) => (
          <option key={p.id} value={p.id}>
            {locale === "np" ? p.nameNp : p.name}
          </option>
        ))}
      </select>

      <select
        aria-label="District"
        disabled={disabled || value.provinceId === undefined}
        value={value.districtId ?? ""}
        onChange={(e) => {
          const districtId = e.target.value ? Number(e.target.value) : undefined;
          onChange?.({ ...value, districtId });
        }}
      >
        <option value="">{locale === "np" ? "जिल्ला छान्नुहोस्" : "Select District"}</option>
        {filteredDistricts.map((d) => (
          <option key={d.id} value={d.id}>
            {locale === "np" ? d.nameNp : d.name}
          </option>
        ))}
      </select>
    </div>
  );
}
