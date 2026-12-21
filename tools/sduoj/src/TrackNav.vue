<template>
  <nav class="track-nav" aria-label="题单与专项">
    <div v-for="[label, links] in shelves" :key="label">
      <strong>{{ label }}</strong>
      <section>
        <a
          v-for="[key, name] in links"
          :key="key"
          :href="trackHref(key)"
          :aria-current="key === active ? 'page' : null"
          >{{ name
          }}<small v-if="['line500', 'oa'].includes(key) && counts[key]">{{
            counts[key]
          }}</small></a
        >
      </section>
    </div>
  </nav>
</template>
<script>
import { shelves, trackHref } from './tracks.js';
export default {
  props: ['active', 'counts'],
  data: () => ({ shelves }),
  methods: { trackHref },
};
</script>
<style>
.track-nav {
  border: 1px solid #e1e4e8;
  border-radius: 4px;
  margin-bottom: 16px;
  overflow: hidden;
}
.track-nav > div {
  display: flex;
  align-items: stretch;
}
.track-nav > div + div {
  border-top: 1px solid #eef0f2;
}
.track-nav strong {
  display: flex;
  align-items: center;
  justify-content: center;
  flex: 0 0 94px;
  font-weight: 600;
  background: #f7f8fa;
  color: #465160;
}
.track-nav section {
  display: flex;
  flex-wrap: wrap;
  gap: 3px 7px;
  padding: 7px 12px;
}
.track-nav a {
  color: #37404c;
  padding: 4px 10px;
  border-radius: 3px;
  white-space: nowrap;
  line-height: 22px;
}
.track-nav a:hover {
  background: #fff1f2;
  color: #a30f16;
}
.track-nav a[aria-current] {
  background: #a60e16;
  color: white;
}
.track-nav small {
  margin-left: 6px;
  font-size: 12px;
  opacity: 0.78;
}
@media (max-width: 700px) {
  .track-nav {
    font-size: 13px;
    margin-bottom: 10px;
  }
  .track-nav strong {
    flex-basis: 48px;
    text-align: center;
    padding: 0 7px;
    line-height: 18px;
  }
  .track-nav section {
    padding: 5px;
    gap: 2px 3px;
  }
  .track-nav a {
    padding: 2px 5px;
  }
  .track-nav small {
    display: none;
  }
}
</style>
