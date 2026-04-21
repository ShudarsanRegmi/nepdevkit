import type { BsDate, NepalAddress } from "@nepdevkit/core";

export interface BsDatePickerProps {
  value?: BsDate | null;
  onChange?: (date: BsDate | null) => void;
  locale?: "en" | "np";
  minDate?: BsDate;
  maxDate?: BsDate;
  disabled?: boolean;
}

export interface AddressPickerProps {
  value?: Partial<NepalAddress>;
  onChange?: (address: Partial<NepalAddress>) => void;
  locale?: "en" | "np";
  includeWard?: boolean;
}

export function BsDatePicker(_props: BsDatePickerProps): never {
  throw new Error("BsDatePicker UI component is not implemented yet");
}

export function AddressPicker(_props: AddressPickerProps): never {
  throw new Error("AddressPicker UI component is not implemented yet");
}
