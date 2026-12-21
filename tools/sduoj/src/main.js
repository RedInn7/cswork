import Vue from 'vue';
import ViewUI from 'view-design';
import 'view-design/dist/styles/iview.css';
import './iview-component.less';
import './site.css';
import App from './App.vue';
Vue.use(ViewUI);
new Vue({ render: (h) => h(App) }).$mount('#app');
