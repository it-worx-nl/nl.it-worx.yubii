'use strict';

const Homey = require('homey');
const HubManager = require('./lib/HubManager');

class YubiiApp extends Homey.App {

  async onInit() {
    this.hubs = new HubManager(this.homey);

    this.log('Yubii Home & Fibaro HC3 app started');
  }

}

module.exports = YubiiApp;
