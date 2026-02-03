# Implementation Plan: Quick Add Bar with Natural Language Parsing

**Feature Branch**: `004-quick-add-nlp`
**Created**: 2026-02-03
**Status**: Ready for Tasks
**Spec Reference**: [spec.md](./spec.md)

---

## 1. Overall Architecture Overview

### Component Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Dashboard Page                            │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                   Task List                          │    │
│  │    (existing TaskList + TaskItem components)         │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              QuickAddBar (NEW)                       │    │
│  │  ┌───────────────────────────────────┐ ┌─────────┐  │    │
│  │  │  Input: "Buy milk tomorrow p1"    │ │  Add ➤  │  │    │
│  │  └───────────────────────────────────┘ └─────────┘  │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
              ┌───────────────────────┐
              │   parseQuickAdd()     │
              │   (parsing utility)   │
              └───────────────────────┘
                          │
                          ▼
              ┌───────────────────────┐
              │  ParsedTask Result    │
              │  - title: string      │
              │  - due_at?: Date      │
              │  - priority: number   │
              │  - tags: string[]     │
              └───────────────────────┘
                          │
                          ▼
              ┌───────────────────────┐
              │  tasksApi.create()    │
              │  (existing endpoint)  │
              └───────────────────────┘
```

### Key Design Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Parsing Location | Frontend-only | No backend changes required; parsing is presentation logic |
| Parser Approach | Regex + date-fns | Simple, fast, no new dependencies needed |
| Position | Fixed bottom | Always visible, doesn't obstruct task list |
| Feedback | Toast notifications | Reuses existing Toast component |
| Tag Storage | Description field | Backend may not support tags field; store as metadata |

### Data Flow

1. User types in QuickAddBar input
2. On Enter press, `parseQuickAdd(input)` extracts components
3. Parsed result mapped to `TaskCreateRequest`
4. `tasksApi.create()` called with parsed data
5. On success: clear input, show toast, refresh task list
6. On error: preserve input, show error toast

---

## 2. Frontend Implementation Phases

### Phase 1: Core Quick Add Bar UI (P1)

**Goal**: Basic floating input bar that creates tasks

**New Files**:
- `frontend/components/QuickAddBar.tsx` - Main component

**Modifications**:
- `frontend/app/dashboard/page.tsx` - Add QuickAddBar to layout

**Tasks**:
1. Create QuickAddBar component with fixed bottom positioning
2. Implement basic form with text input and submit button
3. Connect to existing `tasksApi.create()`
4. Add success/error toast feedback
5. Clear input on successful task creation
6. Integrate into dashboard layout

**Acceptance**:
- [ ] Bar visible at bottom of dashboard
- [ ] Typing "Buy groceries" + Enter creates task
- [ ] Success toast appears
- [ ] Input clears after success

---

### Phase 2: Natural Language Parsing Utilities (P1)

**Goal**: Parse dates, priorities, and tags from natural language input

**New Files**:
- `frontend/lib/quickAddParser.ts` - Parsing functions

**Tasks**:
1. Create `parsePriority()` - Extract p1/p2/p3/p4
2. Create `parseTags()` - Extract #hashtags
3. Create `parseDate()` - Extract date expressions using date-fns
4. Create `parseQuickAdd()` - Orchestrate all parsers, return ParsedTask
5. Create `cleanTitle()` - Remove parsed elements from input

**Acceptance**:
- [ ] "Task p1" → priority: 1
- [ ] "Task #work #urgent" → tags: ["work", "urgent"]
- [ ] "Task tomorrow" → due_at: tomorrow's date
- [ ] "Buy milk tomorrow p1 #shopping" → all fields parsed correctly

---

### Phase 3: Parser Integration (P1)

**Goal**: Connect parsing utilities to QuickAddBar

**Modifications**:
- `frontend/components/QuickAddBar.tsx` - Use parseQuickAdd()
- `frontend/lib/types.ts` - Add ParsedTask interface (if needed)

**Tasks**:
1. Import and use parseQuickAdd() in QuickAddBar
2. Map ParsedTask to TaskCreateRequest
3. Store tags in description as JSON metadata (if tags field not supported)
4. Test end-to-end flow with complex inputs

**Acceptance**:
- [ ] "Call mom tomorrow p1" creates task with correct date and priority
- [ ] "Email boss #work" creates task with tag stored
- [ ] Unparseable input gracefully becomes title

---

### Phase 4: Polish & Edge Cases (P2)

**Goal**: Handle edge cases, improve UX, mobile support

**Modifications**:
- `frontend/components/QuickAddBar.tsx` - Edge cases, mobile styles

**Tasks**:
1. Handle empty/whitespace input (no-op)
2. Handle "only modifiers" input (e.g., "p1 #work")
3. Preserve input on network error
4. Add loading state during submission
5. Add placeholder with example text
6. Ensure mobile responsiveness (sticky, above keyboard)
7. Add keyboard accessibility (focus management)

**Acceptance**:
- [ ] Empty input does nothing on Enter
- [ ] Network error shows toast, preserves input
- [ ] Mobile viewport shows usable bar
- [ ] Placeholder shows "Buy milk tomorrow p1 #shopping"

---

## 3. Parsing Logic Details

### Priority Parser

```typescript
// Pattern: p1, p2, p3, p4 (case insensitive, word boundary)
const PRIORITY_PATTERN = /\b[pP]([1-4])\b/;

function parsePriority(input: string): { priority: number; remaining: string } {
  const match = input.match(PRIORITY_PATTERN);
  if (match) {
    return {
      priority: parseInt(match[1], 10),
      remaining: input.replace(PRIORITY_PATTERN, '').trim()
    };
  }
  return { priority: 4, remaining: input }; // Default P4
}
```

### Tag Parser

```typescript
// Pattern: #word (alphanumeric, hyphens, underscores)
const TAG_PATTERN = /#([\w-]+)/g;

function parseTags(input: string): { tags: string[]; remaining: string } {
  const tags: string[] = [];
  let remaining = input;

  const matches = input.matchAll(TAG_PATTERN);
  for (const match of matches) {
    tags.push(match[1]);
    remaining = remaining.replace(match[0], '').trim();
  }

  return { tags, remaining };
}
```

### Date Parser

```typescript
import { addDays, nextDay, setHours, setMinutes, parse } from 'date-fns';

// Patterns to match (order matters - most specific first)
const DATE_PATTERNS = [
  // Relative days
  { pattern: /\btoday\b/i, handler: () => new Date() },
  { pattern: /\btomorrow\b/i, handler: () => addDays(new Date(), 1) },
  { pattern: /\byesterday\b/i, handler: () => addDays(new Date(), -1) },

  // "in X days/weeks"
  { pattern: /\bin (\d+) days?\b/i, handler: (m) => addDays(new Date(), parseInt(m[1])) },
  { pattern: /\bin (\d+) weeks?\b/i, handler: (m) => addDays(new Date(), parseInt(m[1]) * 7) },

  // "next Monday/Tuesday/etc"
  { pattern: /\bnext (monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b/i,
    handler: (m) => nextDay(new Date(), dayNameToNumber(m[1])) },

  // Day names (this week)
  { pattern: /\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b/i,
    handler: (m) => nextDay(new Date(), dayNameToNumber(m[1])) },

  // "next week" (next Monday)
  { pattern: /\bnext week\b/i, handler: () => nextDay(new Date(), 1) },

  // Time only: "3pm", "15:00", "3:30pm"
  { pattern: /\b(\d{1,2})(?::(\d{2}))?\s*(am|pm)?\b/i, handler: parseTimeToday },
];

function parseDate(input: string): { date: Date | null; remaining: string } {
  for (const { pattern, handler } of DATE_PATTERNS) {
    const match = input.match(pattern);
    if (match) {
      return {
        date: handler(match),
        remaining: input.replace(pattern, '').trim()
      };
    }
  }
  return { date: null, remaining: input };
}
```

### Main Parser Orchestrator

```typescript
interface ParsedTask {
  title: string;
  due_at: Date | null;
  priority: number;
  tags: string[];
}

function parseQuickAdd(input: string): ParsedTask {
  let remaining = input.trim();

  // Parse in order: priority, tags, date (order can affect results)
  const { priority, remaining: afterPriority } = parsePriority(remaining);
  remaining = afterPriority;

  const { tags, remaining: afterTags } = parseTags(remaining);
  remaining = afterTags;

  const { date, remaining: afterDate } = parseDate(remaining);
  remaining = afterDate;

  // Clean up title: collapse whitespace, trim
  const title = remaining.replace(/\s+/g, ' ').trim();

  return {
    title: title || input.trim(), // Fallback to original if title empty
    due_at: date,
    priority,
    tags
  };
}
```

---

## 4. UX & Visual Design Guidelines

### Visual Specifications

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                  │
│  ┌────────────────────────────────────────────────────┐ ┌─────┐ │
│  │ ✚  Add a task... "Buy milk tomorrow p1 #shopping"  │ │ Add │ │
│  └────────────────────────────────────────────────────┘ └─────┘ │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Styling Guidelines

| Element | Desktop | Mobile |
|---------|---------|--------|
| Position | `fixed bottom-0` | `fixed bottom-0` |
| Width | Full width with max-w-4xl, centered | Full width, small padding |
| Height | ~56px | ~48px |
| Background | White with shadow-lg | White with shadow-lg |
| Border | Rounded top corners | None (flat) |
| Input | flex-1, no border, large text | Same |
| Button | Primary blue, rounded | Same, touch-friendly size |
| Z-index | 50 (above content, below modals) | Same |

### Tailwind Classes

```tsx
// Container
<div className="fixed bottom-0 left-0 right-0 z-50 bg-white shadow-lg border-t border-gray-200 px-4 py-3">
  <div className="max-w-4xl mx-auto flex items-center gap-3">

    // Input
    <input
      className="flex-1 bg-transparent text-lg placeholder-gray-400 focus:outline-none"
      placeholder='Add a task... "Buy milk tomorrow p1 #shopping"'
    />

    // Button
    <button className="px-4 py-2 bg-blue-500 hover:bg-blue-600 text-white rounded-lg font-medium transition-colors disabled:opacity-50">
      Add
    </button>
  </div>
</div>
```

### Interaction States

1. **Empty**: Placeholder visible, button enabled
2. **Typing**: Input focused, placeholder hidden
3. **Submitting**: Button shows loading spinner, input disabled
4. **Success**: Input clears, toast appears, button returns to normal
5. **Error**: Input preserved, error toast appears, button returns to normal

### Accessibility

- Input has `aria-label="Quick add task"`
- Button has visible text "Add"
- Enter key submits form
- Escape key clears input (optional enhancement)
- Focus trap not needed (not a modal)

---

## 5. Edge Cases & Error Handling

### Input Edge Cases

| Input | Expected Behavior |
|-------|-------------------|
| Empty string | No-op (do nothing) |
| Whitespace only | No-op (do nothing) |
| `"p1"` (only priority) | Create task with title "p1", priority P4 (no extraction) |
| `"#work"` (only tag) | Create task with title "#work", no tag extraction |
| `"p1 #work tomorrow"` (no title) | Create task with title "p1 #work tomorrow" (fallback) |
| `"Buy milk p1 p2"` (multiple priorities) | Use first: priority P1, title "Buy milk p2" |
| `"Task #work-life #C++"` (special chars) | Tags: ["work-life"], title includes "#C++" |
| `"Meeting yestermonth"` (invalid date) | Title: "Meeting yestermonth", no due date |

### Error Handling

```typescript
async function handleSubmit() {
  const trimmed = input.trim();
  if (!trimmed) return; // No-op for empty

  setIsSubmitting(true);

  try {
    const parsed = parseQuickAdd(trimmed);

    // Validate title exists
    if (!parsed.title) {
      toast.error('Please enter a task title');
      return;
    }

    await tasksApi.create(userId, {
      title: parsed.title,
      description: parsed.tags.length > 0
        ? JSON.stringify({ tags: parsed.tags })
        : undefined,
      due_at: parsed.due_at?.toISOString(),
      priority: parsed.priority
    });

    setInput(''); // Clear on success
    toast.success('Task created!');
    refreshTasks(); // Trigger task list refresh

  } catch (error) {
    // Preserve input on error
    toast.error('Failed to create task. Please try again.');
    console.error('Quick add error:', error);
  } finally {
    setIsSubmitting(false);
  }
}
```

### Network Error Recovery

1. Show error toast with clear message
2. Preserve user's input text
3. Re-enable form for retry
4. No auto-retry (user initiates)

---

## 6. Testing Plan

### Unit Tests: Parser Functions

```typescript
// quickAddParser.test.ts

describe('parsePriority', () => {
  it('extracts p1', () => {
    expect(parsePriority('Task p1')).toEqual({ priority: 1, remaining: 'Task' });
  });

  it('is case insensitive', () => {
    expect(parsePriority('Task P2')).toEqual({ priority: 2, remaining: 'Task' });
  });

  it('defaults to P4', () => {
    expect(parsePriority('Task')).toEqual({ priority: 4, remaining: 'Task' });
  });

  it('uses first priority if multiple', () => {
    expect(parsePriority('Task p1 p2')).toEqual({ priority: 1, remaining: 'Task p2' });
  });
});

describe('parseTags', () => {
  it('extracts single tag', () => {
    expect(parseTags('Task #work')).toEqual({ tags: ['work'], remaining: 'Task' });
  });

  it('extracts multiple tags', () => {
    expect(parseTags('Task #work #urgent')).toEqual({ tags: ['work', 'urgent'], remaining: 'Task' });
  });

  it('handles hyphenated tags', () => {
    expect(parseTags('Task #work-life')).toEqual({ tags: ['work-life'], remaining: 'Task' });
  });
});

describe('parseDate', () => {
  beforeEach(() => {
    jest.useFakeTimers().setSystemTime(new Date('2026-02-03'));
  });

  it('parses "tomorrow"', () => {
    const result = parseDate('Task tomorrow');
    expect(result.date).toEqual(new Date('2026-02-04'));
  });

  it('parses "next Monday"', () => {
    const result = parseDate('Task next Monday');
    expect(result.date?.getDay()).toBe(1); // Monday
  });

  it('parses "in 3 days"', () => {
    const result = parseDate('Task in 3 days');
    expect(result.date).toEqual(new Date('2026-02-06'));
  });
});

describe('parseQuickAdd', () => {
  it('parses complete input', () => {
    const result = parseQuickAdd('Buy milk tomorrow p1 #shopping');
    expect(result).toEqual({
      title: 'Buy milk',
      due_at: expect.any(Date),
      priority: 1,
      tags: ['shopping']
    });
  });

  it('handles plain text', () => {
    const result = parseQuickAdd('Buy groceries');
    expect(result).toEqual({
      title: 'Buy groceries',
      due_at: null,
      priority: 4,
      tags: []
    });
  });
});
```

### Integration Tests: QuickAddBar Component

```typescript
// QuickAddBar.test.tsx

describe('QuickAddBar', () => {
  it('renders input and button', () => {
    render(<QuickAddBar />);
    expect(screen.getByPlaceholderText(/add a task/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /add/i })).toBeInTheDocument();
  });

  it('creates task on Enter', async () => {
    const createTask = jest.fn().mockResolvedValue({});
    render(<QuickAddBar onCreateTask={createTask} />);

    await userEvent.type(screen.getByRole('textbox'), 'Buy milk{enter}');

    expect(createTask).toHaveBeenCalledWith({
      title: 'Buy milk',
      priority: 4
    });
  });

  it('clears input on success', async () => {
    render(<QuickAddBar />);
    const input = screen.getByRole('textbox');

    await userEvent.type(input, 'Buy milk{enter}');
    await waitFor(() => {
      expect(input).toHaveValue('');
    });
  });

  it('preserves input on error', async () => {
    const createTask = jest.fn().mockRejectedValue(new Error('Network error'));
    render(<QuickAddBar onCreateTask={createTask} />);
    const input = screen.getByRole('textbox');

    await userEvent.type(input, 'Buy milk{enter}');
    await waitFor(() => {
      expect(input).toHaveValue('Buy milk');
    });
  });
});
```

### Manual Test Cases

| Test Case | Input | Expected Result |
|-----------|-------|-----------------|
| Basic task | "Buy groceries" | Task created with title, P4, no date |
| With priority | "Fix bug p1" | Task with P1 priority |
| With date | "Call mom tomorrow" | Task with tomorrow's date |
| With tag | "Email boss #work" | Task with tag stored |
| Combined | "Submit report Friday p2 #deadline" | All fields parsed |
| Empty | "" (enter) | Nothing happens |
| Mobile | Test on 375px viewport | Bar visible, keyboard works |

---

## 7. Deployment & Notes

### Files to Create

1. `frontend/lib/quickAddParser.ts` - Parsing utilities
2. `frontend/components/QuickAddBar.tsx` - UI component

### Files to Modify

1. `frontend/app/dashboard/page.tsx` - Add QuickAddBar
2. `frontend/lib/types.ts` - Add ParsedTask interface (optional)

### Dependencies

- **Existing**: date-fns (already installed)
- **New**: None required

### Feature Flag (Optional)

If gradual rollout is desired:
```typescript
const QUICK_ADD_ENABLED = process.env.NEXT_PUBLIC_QUICK_ADD_ENABLED === 'true';
```

### Performance Considerations

- Parsing is synchronous and fast (regex-based)
- No debouncing needed (parsing only happens on submit)
- Task list refresh uses existing React Query cache invalidation

### Backend Notes

- **No backend changes required** for core functionality
- Tags stored in description as JSON: `{"tags": ["work", "urgent"]}`
- Future: If tags field added to Task model, update parser to use it

### Mobile Considerations

- Test on iOS Safari (keyboard behavior)
- Test on Android Chrome
- Ensure input doesn't get hidden behind keyboard
- Consider `position: sticky` if fixed causes issues

### Browser Support

- Chrome, Firefox, Safari, Edge (latest)
- Mobile Safari, Chrome for Android

---

## Appendix: API Reference

### Existing Endpoint Used

```
POST /api/{user_id}/tasks

Request Body:
{
  "title": "string (required)",
  "description": "string (optional)",
  "due_at": "ISO 8601 datetime (optional)",
  "priority": "1-4 (optional, default 4)"
}

Response:
{
  "id": "uuid",
  "title": "string",
  "description": "string | null",
  "due_at": "datetime | null",
  "priority": 4,
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

### ParsedTask Interface

```typescript
interface ParsedTask {
  title: string;          // Cleaned title after removing parsed elements
  due_at: Date | null;    // Extracted date or null
  priority: number;       // 1-4, defaults to 4
  tags: string[];         // Extracted hashtags (empty array if none)
}
```

---

## Decision Log

| Decision | Options Considered | Choice | Rationale |
|----------|-------------------|--------|-----------|
| Parser location | Backend vs Frontend | Frontend | No API changes, faster iteration, parsing is UI logic |
| Date library | chrono-node vs date-fns | date-fns | Already installed, sufficient for our patterns |
| Tag storage | New field vs description | Description JSON | No backend migration needed |
| Position | Top vs Bottom | Bottom | Matches mobile patterns (chat apps), thumb-friendly |
| Confirmation | Before vs After | None (instant) | Speed is key differentiator per spec |

---

**Ready for**: `/sp.tasks` to generate implementation tasks
