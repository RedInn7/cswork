'use client';

import { useEffect, useRef } from 'react';
import { askedText, stopHeat, type RouteStop } from '@/lib/route-stops';

/** Per-stage counts under the stage lens, or the whole stop. */
export function stopCounts(stop: RouteStop, stage: string) {
  return stage ? (stop.stages?.[stage] ?? stop) : stop;
}

/**
 * The 35 topics as an ordered topic directory, in curriculum order. Native radios give
 * one Tab stop and arrow keys between stops; choosing a stop filters the list.
 */
export function RouteLine({
  stops,
  currentSlug,
  selected,
  onSelect,
  stage,
  stageName,
  member,
  english,
  disabled,
  folded,
}: {
  stops: RouteStop[];
  currentSlug: string;
  selected: string;
  onSelect: (slug: string) => void;
  stage: string;
  stageName: string;
  member: boolean;
  english: boolean;
  disabled?: boolean;
  folded: boolean;
}) {
  const box = useRef<HTMLDivElement>(null);
  // Scroll only the topic directory, never the entire page.
  useEffect(() => {
    const scroller = box.current;
    if (!scroller || folded) return;
    const item = selected
      ? scroller.querySelector('input:checked')?.closest<HTMLElement>('.route-stop')
      : scroller.querySelector<HTMLElement>('[data-current]');
    if (
      item &&
      (item.offsetTop < scroller.scrollTop ||
        item.offsetTop + item.offsetHeight >
          scroller.scrollTop + scroller.clientHeight)
    ) {
      scroller.scrollTop = Math.max(
        0,
        item.offsetTop - scroller.clientHeight / 3,
      );
    }
  }, [currentSlug, selected, folded, stops.length]);
  const t = (zh: string, en: string) => (english ? en : zh);
  // Heat dots in thirds of the most asked stop's company count.
  const hottest = Math.max(1, ...stops.map((stop) => stop.companies ?? 0));
  return (
    <div className="route-scroll" ref={box}>
      <fieldset className="route-stops" disabled={disabled}>
        <legend className="sr-only">{t('专题目录', 'Topics')}</legend>
        {stops.map((stop, i) => {
          const { solved, total } = stopCounts(stop, stage);
          const state =
            total === 0
              ? 'empty'
              : member && solved === total
                ? 'done'
                : member && solved > 0
                  ? 'partial'
                  : 'todo';
          const name = english ? stop.titleEn || stop.title : stop.title;
          const left = total - solved;
          const label =
            (member
              ? stage
                ? t(
                    `第 ${i + 1} 站：${name}，${stageName}已通过 ${solved}/${total}`,
                    `Stop ${i + 1}: ${name}, ${solved} of ${total} ${stageName} problems solved`,
                  )
                : t(
                    `第 ${i + 1} 站：${name}，已通过 ${solved}/${total}`,
                    `Stop ${i + 1}: ${name}, ${solved} of ${total} solved`,
                  )
              : t(
                  `第 ${i + 1} 站：${name}，共 ${total} 题`,
                  `Stop ${i + 1}: ${name}, ${total} problems`,
                )) +
            (stop.slug === currentSlug
              ? t('，下一站', ', next stop')
              : member && total && !left
                ? t('，已全部通过', ', all solved')
                : member && left > 0 && left <= 3
                  ? t(`，还差 ${left} 题`, `, ${left} to go`)
                  : '') +
            (stop.companies ? t('，', ', ') + askedText(stop, !english) : '');
          const heat = stopHeat(stop.companies, hottest);
          return (
            <label
              key={stop.slug}
              className="route-stop"
              data-state={state}
              data-group={
                stop.start ? t(stop.group.zh, stop.group.en) : undefined
              }
              data-current={stop.slug === currentSlug || undefined}
              title={label}
            >
              <input
                className="sr-only"
                type="radio"
                name="route-stop"
                id={`route-stop-${stop.slug}`}
                value={stop.slug}
                checked={selected === stop.slug}
                disabled={total === 0 && selected !== stop.slug}
                aria-label={label}
                onChange={() => onSelect(stop.slug)}
                // A second click on the chosen stop shows the whole line again.
                onClick={() => {
                  if (selected === stop.slug) onSelect('');
                }}
              />
              <span className="route-dot" aria-hidden="true" />
              {heat > 0 && (
                <span
                  className="route-heat"
                  data-heat={heat}
                  aria-hidden="true"
                />
              )}
              <span className="route-label" aria-hidden="true">
                {name}
              </span>
              <span className="route-size" aria-hidden="true">
                {member ? `${solved}/${total}` : total}
              </span>
            </label>
          );
        })}
      </fieldset>
    </div>
  );
}
