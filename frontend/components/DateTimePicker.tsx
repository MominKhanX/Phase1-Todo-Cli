'use client';

/**
 * DateTimePicker Component (T14)
 *
 * Wrapper around react-datepicker with:
 * - Calendar date selection
 * - Time selection (15-minute intervals)
 * - Clear button to remove date
 * - Tailwind styling
 * - Mobile-friendly with portal mode
 */

import { useState, useEffect } from 'react';
import DatePicker from 'react-datepicker';
import 'react-datepicker/dist/react-datepicker.css';

interface DateTimePickerProps {
  selected: Date | null;
  onChange: (date: Date | null) => void;
  placeholder?: string;
  disabled?: boolean;
}

export default function DateTimePicker({
  selected,
  onChange,
  placeholder = 'Select due date',
  disabled = false
}: DateTimePickerProps) {
  const [isMobile, setIsMobile] = useState(false);

  useEffect(() => {
    // Check if mobile on mount and window resize
    const checkMobile = () => {
      setIsMobile(window.innerWidth < 640);
    };
    checkMobile();
    window.addEventListener('resize', checkMobile);
    return () => window.removeEventListener('resize', checkMobile);
  }, []);

  return (
    <DatePicker
      selected={selected}
      onChange={onChange}
      showTimeSelect
      timeFormat="HH:mm"
      timeIntervals={15}
      dateFormat="MMM d, yyyy h:mm aa"
      placeholderText={placeholder}
      isClearable
      disabled={disabled}
      className="input-field w-full"
      wrapperClassName="w-full"
      calendarClassName="shadow-lg"
      withPortal={isMobile}
      minDate={new Date()} // Don't allow past dates for new tasks
      showPopperArrow={false}
    />
  );
}
